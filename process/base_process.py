from abc import ABC, abstractmethod

class BaseProcess(ABC):
    def __init__(self, session):
        self.session = session

    @abstractmethod
    def run(self):
        #Run the test process
        self.session.logger.info(f"Running process test (Generic)")
