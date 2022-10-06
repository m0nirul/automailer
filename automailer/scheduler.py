from abc import ABC, abstractmethod


class EmailScheduler(ABC):
    @abstractmethod
    def schedule_email(self, email, trigger):
        pass
    
    @abstractmethod
    def cancel_email(self, email_id):
        pass
    
    @abstractmethod
    def list_scheduled_emails(self):
        pass