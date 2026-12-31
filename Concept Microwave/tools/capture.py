"""Capture Rev B binary frames to CSV, or decode a saved binary file.

Live: python tools/capture.py --port COM3 --output data/trial.csv --seconds 120
File: python tools/capture.py --input data/trial.bin --output data/trial.csv
Live capture needs pyserial. Decoding and tests need only the standard library.
"""
import argparse
import binascii
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import struct
import sys
import time

FRAME_SIZE = 16
SYNC = b'\xaa\x55'
FIELDS = ['epoch','sequence','time_s','raw_adc','filtered_counts','state','adc_rail',
          'overruns','mains_hz','flags']


class Decoder:
    def __init__(self):
        self.buffer = bytearray()
        self.bad_frames = 0
        self.discarded_bytes = 0
        self.sequence_gaps = 0
        self.last_sequence = None
        self.wraps = 0
        self.epoch = 0

    def feed(self, data, sample_rate=1000.0):
        self.buffer.extend(data)
        records = []
        while len(self.buffer)>=FRAME_SIZE:
            if self.buffer[:2]!=SYNC:
                del self.buffer[0];self.discarded_bytes+=1
                continue
            frame = self.buffer[:FRAME_SIZE]
            crc = struct.unpack_from('<H',frame,14)[0]
            if frame[2]!=1 or (frame[3]&128) or binascii.crc_hqx(frame[2:14],0xffff)!=crc:
                del self.buffer[0];self.bad_frames+=1
                continue
            seq,raw,filt,overruns = struct.unpack_from('<IHhH',frame,4)
            if raw>1023:
                del self.buffer[0];self.bad_frames+=1
                continue
            del self.buffer[:FRAME_SIZE]
            flags = frame[3]
            if self.last_sequence is not None:
                delta = (seq-self.last_sequence)&0xffffffff
                if delta==0 or delta>=0x80000000:
                    self.epoch+=1;self.wraps=0
                else:
                    if seq<self.last_sequence:self.wraps+=1
                    self.sequence_gaps+=delta-1
            self.last_sequence=seq
            state = 'WARMUP' if flags&1 else 'CALIBRATING' if flags&2 else 'ALARM' if flags&4 else 'MONITORING'
            records.append({'epoch':self.epoch,'sequence':seq,
                            'time_s':(seq+self.wraps*2**32)/sample_rate,
                            'raw_adc':raw,'filtered_counts':filt/16.0,'state':state,
                            'adc_rail':bool(flags&8),'overruns':overruns,
                            'mains_hz':50 if flags&64 else 60,'flags':flags})
        return records


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--port',help='Uno serial port, e.g. COM3 or /dev/ttyACM0')
    source.add_argument('--input',type=Path,help='Existing binary capture')
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--seconds',type=float,default=0,help='Live duration; 0 means until Ctrl+C')
    parser.add_argument('--sample-rate',type=float,default=1000.0,help='Measured sample rate for timestamps')
    parser.add_argument('--label',default='',help='Experimental conditions, target and lighting')
    args=parser.parse_args()
    if args.sample_rate<=0 or args.seconds<0:parser.error('Invalid sample rate/duration')
    args.output.parent.mkdir(parents=True,exist_ok=True)
    meta_path=args.output.with_suffix('.metadata.json')
    if args.output.exists() or meta_path.exists():parser.error('Output or metadata already exists; choose a new filename')
    if args.port:
        try:import serial
        except ImportError:parser.error('Install tools/requirements.txt for live capture: python -m pip install -r tools/requirements.txt')
        stream=serial.Serial(args.port,250000,timeout=0.25)
    else:
        stream=args.input.open('rb')
    decoder=Decoder();count=0;start=time.monotonic();mains_seen=set()
    started=datetime.now(timezone.utc).isoformat()
    try:
        with stream, args.output.open('x',newline='',encoding='utf-8') as output:
            writer=csv.DictWriter(output,fieldnames=FIELDS);writer.writeheader()
            while not args.port or not args.seconds or time.monotonic()-start<args.seconds:
                data=stream.read(1024)
                if not data and not args.port:break
                for record in decoder.feed(data,args.sample_rate):
                    writer.writerow(record);count+=1;mains_seen.add(record['mains_hz'])
    except KeyboardInterrupt:
        pass
    finally:
        metadata={'revision':'B','started_utc':started,'duration_wall_s':time.monotonic()-start,
                  'label':args.label,'sample_rate_for_timestamps_hz':args.sample_rate,
                  'mains_hz_seen':sorted(mains_seen),'frames':count,
                  'sequence_gaps':decoder.sequence_gaps,'bad_frames':decoder.bad_frames,
                  'discarded_bytes':decoder.discarded_bytes,'trailing_bytes':len(decoder.buffer),
                  'source':args.port or str(args.input)}
        meta_path.write_text(json.dumps(metadata,indent=2)+'\n')
        print(json.dumps(metadata,indent=2),file=sys.stderr)


if __name__=='__main__':
    main()
