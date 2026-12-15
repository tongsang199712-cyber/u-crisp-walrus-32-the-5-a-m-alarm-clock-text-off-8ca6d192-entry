[![make.fun · u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/tongsang199712-cyber/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192/tongsang199712-cyber/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192)

# The 5 A.M. Alarm Clock Text-Off

Entry for the make.fun bounty
[u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192](https://make.fun/bounty/u-crisp-walrus-32-the-5-a-m-alarm-clock-text-off-8ca6d192):
write the funniest one-line text an alarm clock could send you at 5 A.M.

## The line

> Good morning, it's 5 a.m. and I am the only appliance here legally allowed to scream at you.

92 characters, one line, ends with a period. The angle: a cheerful
greeting over a faintly smug appliance enjoying its one licensed moment
of power, with the punch last so it lands on the first read. Snooze-button,
past-self and hostage angles were drafted and dropped as tired or crowded.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`, falling back to `./output/entry.txt` when `/output`
is not writable. Before writing it asserts the gate and brief rules:
UTF-8 text, 1–140 characters, not only whitespace, a single line with
tidy spacing, ending with a period. The output is deterministic — every
run writes the same bytes.

```bash
python3 -P -s main.py
cat /output/entry.txt   # or ./output/entry.txt on the fallback path
```

## License

MIT — see [LICENSE](LICENSE).
