# Measurement records

Store each experiment's CSV and generated metadata sidecar here, using a unique
trial name. See [capture instructions](../docs/data-format.md).

Record hardware revision, measured component values, sensor orientation,
target/material/speed, liquid/glass, distance, power source, lighting, mains
frequency, measured ADC sample rate, settling and unexpected behavior. Record
misses and false alarms as well as alerts. Keep raw ADC data alongside the
filtered result; a latched LED alone is not a useful performance record.

Raw CSV/binary captures are ignored by Git by default. Add selected reviewable
measurements explicitly with `git add -f`, together with metadata and a concise
description. No physical measurements have been collected for Rev B yet.
