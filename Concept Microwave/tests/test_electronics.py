"""Meaningful checks of the response target, float32 notch and data transport."""
import binascii
import math
from pathlib import Path
import random
import struct
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from analyze_design import analog, characterize, db, digital, f32, notch_coefficients, VALUES, DESIGN
from capture import Decoder


def frame(seq,raw=512,filtered=0,flags=0,overruns=0):
    body=struct.pack('<BBIHhH',1,flags,seq,raw,filtered,overruns)
    return b'\xaa\x55'+body+struct.pack('<H',binascii.crc_hqx(body,0xffff))


class ResponseTests(unittest.TestCase):
    def test_analog_gain_band_and_antialias(self):
        r=characterize(analog)
        self.assertTrue(69.5<r['peak_gain_db']<70.5)
        self.assertTrue(2.7<r['lower_3db_hz']<3.3)
        self.assertTrue(76<r['upper_3db_hz']<84)
        self.assertLess(db(analog(500))-r['peak_gain_db'],-60)

    def test_both_mains_settings(self):
        for mains in [50,60]:
            r=characterize(lambda f:analog(f)*digital(f,mains))
            self.assertTrue(72<r['upper_3db_hz']<88)
            for error in [-.1,0,.1]:
                self.assertLess(db(digital(2*mains+error,mains)),-60)
            self.assertGreater(db(digital(20,mains)),-.1)

    def test_single_precision_time_domain_notch(self):
        # Round every multiply/add like AVR float, not a double-precision-only null.
        for mains in [50,60]:
            b0,b1,b2,a1,a2=notch_coefficients(mains)
            state=[[0.,0.],[0.,0.]]
            energy=0.;n=0
            for i in range(12000):
                x=f32(100*math.sin(2*math.pi*2*mains*i/DESIGN['measured_sample_rate_hz']))
                for st in state:
                    y=f32(f32(b0*x)+st[0])
                    st[0]=f32(f32(f32(b1*x)-f32(a1*y))+st[1])
                    st[1]=f32(f32(b2*x)-f32(a2*y));x=y
                if i>=2000:energy+=x*x;n+=1
            attenuation=db(math.sqrt(energy/n)/(100/math.sqrt(2)))
            self.assertLess(attenuation,-60)

    def test_passive_tolerances_do_not_destroy_passband(self):
        rng=random.Random(2000)
        for _ in range(100):
            values={k:v*(1+rng.uniform(-1,1)*(.01 if k.startswith('R') else .10 if k in ['C1','C2','C6','C7'] else .05 if k=='C19' else .02 if k in ['C5','C8','C15','C16','C17','C18'] else .20)) for k,v in VALUES.items()}
            gains=[db(analog(f,values)) for f in [3,10,20,40,80]]
            self.assertTrue(all(65<g<72 for g in gains),gains)


class TransportTests(unittest.TestCase):
    def test_fragmentation_corruption_and_recovery(self):
        bad=bytearray(frame(1));bad[8]^=0x80
        stream=b'noise'+frame(0,filtered=-24)+bad+frame(2,flags=64,overruns=1)
        decoder=Decoder();records=[]
        for i in range(0,len(stream),3):records+=decoder.feed(stream[i:i+3])
        self.assertEqual([r['sequence'] for r in records],[0,2])
        self.assertEqual(records[0]['filtered_counts'],-1.5)
        self.assertEqual(records[1]['mains_hz'],50)
        self.assertEqual(decoder.sequence_gaps,1)
        self.assertGreater(decoder.bad_frames,0)

    def test_wrap_and_board_reset(self):
        d=Decoder();r=d.feed(frame(0xffffffff)+frame(0)+frame(100)+frame(0))
        self.assertGreater(r[1]['time_s'],r[0]['time_s'])
        self.assertEqual(r[3]['epoch'],1)


if __name__=='__main__':
    unittest.main()
