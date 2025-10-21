import uuid
from django.db import models

class AuditedModel(models.Model):
    """
    Base pour les modèles du projet.
    - UUID 
    - Timestamps de création/mise à jour
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.__class__.__name__}({self.id})"
