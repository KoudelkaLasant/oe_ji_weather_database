from datetime import datetime, timedelta

class clock():
    def __init__(self):
        self.latest_time = datetime.now()
    def has_enough_time_passed(self, interval = timedelta(hours=1)):
        time_now = datetime.now()
        if time_now - self.latest_time > interval:
            self.latest_time = time_now
            return True
        return False