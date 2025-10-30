from abc import abstractmethod, ABC


class BaseRepository(ABC):
    @abstractmethod
    def add(self, entity):
        pass

    @abstractmethod
    def get(self, entity_id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def delete(self, entity_id):
        pass