from process.base_process import BaseProcess
from plugin_system.plugin_loader import autodetect_devices

class AttenuatorSweep(BaseProcess):
    def __init__(self):
        super().__init__()
        self.opm = None
        self.attn = None

    def run(self)->int:
        self.session.logger.info("Running Attenuator Sweep Process")

    #Attempt to connect to the required instruments (OPM and attenuator)
    def _connect_inst(self):
        pass