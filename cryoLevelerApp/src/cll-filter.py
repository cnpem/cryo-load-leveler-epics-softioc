from devsup.db import getRecord


class Filter():
    def __init__(self, rec, prefix):
        self.cll_setpoint = getRecord(f'{prefix}:CLLOutput')
        self.deadband = getRecord(f'{prefix}:CLLPowerDeadband-RB')
        self.target = getRecord(f'{prefix}:TargetHeaterPwr')

        self.previous_reading = 0
        self.stable_reading_cnt = 0
        self.stable_window_size = 5

    def process(self, rec, reason):
        if rec.VAL > self.deadband.VAL:
            self.stable_reading_cnt += 1
        else:
            self.stable_reading_cnt = 0

        if self.stable_reading_cnt == self.stable_window_size:
            self.cll_setpoint.VAL = self.target.VAL
            self.cll_setpoint.scan(sync=True)

    def detach(self, rec):
        pass


def build(rec, args):
    return Filter(rec, prefix)
