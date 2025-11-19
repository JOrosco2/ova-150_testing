from abc import ABC, abstractmethod

class OSAInterface(ABC):
    @abstractmethod
    def connect(self): pass
    @abstractmethod
    def set_start_wvl(self, start_wvl: float): pass
    @abstractmethod
    def get_start_wvl(self): pass
    @abstractmethod
    def set_stop_wvl(self, stop_wvl: float): pass
    @abstractmethod
    def get_stop_wvl(self): pass
    @abstractmethod
    def set_sweep_mode(self, mode: int): pass
    @abstractmethod
    def get_sweep_mode(self): pass
    @abstractmethod
    def start_sweep(self): pass
    @abstractmethod
    def get_num_points(self): pass
    @abstractmethod
    def set_num_points(self, num_points: int): pass
    @abstractmethod
    def get_trace_data(self, trace: int): pass
    @abstractmethod
    def start_sweep(self): pass

class CLIInterface(ABC):
    @abstractmethod
    def connect(self): pass
    @abstractmethod
    def write_reg(self,reg: str,data: str): pass
    @abstractmethod
    def read_reg(self,reg: str): pass
    @abstractmethod
    def read_port(self): pass

class OPMInterface(ABC):
    @abstractmethod
    def connect(self): pass
    @abstractmethod
    def set_wavelength(self,wvl:float): pass
    @abstractmethod
    def set_opm_channel(self,ch:int): pass
    @abstractmethod
    def read_power(self): pass
    @abstractmethod
    def set_dark(self): pass

class DAQInterface(ABC):
    @abstractmethod
    def connect(self): pass
    @abstractmethod
    def set_channel(self,ch:int,type:int):pass
    @abstractmethod
    def read_data(self):pass

class SourceInterface(ABC):
    @abstractmethod
    def connect(self): pass
    @abstractmethod
    def getSourceSetup(self): pass
    @abstractmethod
    def setSourceState(self,ch:int,state:int): pass
    @abstractmethod
    def setSourcePower(self,ch:int,pow:float): pass
    @abstractmethod
    def setSourcePowerABS(self,ch:int,abs_pow:float): pass
    @abstractmethod
    def getSourcePower(self,ch:int): pass
    @abstractmethod
    def getSourcePowerABS(self,ch:int): pass