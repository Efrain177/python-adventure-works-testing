class PersonModel:
    def __init__(self, personId: int, firstName: str, lastName: str, email: str = None, phone = None):
        self.personId = personId
        self.firstName = firstName
        self.lastName = lastName
        self.email = email
        self.phone = phone

    @property
    def fullName(self) -> str:
        return f'{self.firstName} {self.lastName}'

    def to_dict(self) -> dict:
        return {
            "id": self.personId,
            "fullName": self.fullName,
            "email": self.email,
            "phone": self.phone
        }

    def __repr__(self):
        return f'PersonModel(personId={self.personId}, fullName={self.fullName}, email={self.email}, phone={self.phone})'
