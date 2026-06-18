from datetime import datetime, timedelta

def add(moment):
    moment_after_adding = moment + timedelta(seconds=1_000_000_000)
    return moment_after_adding

   
