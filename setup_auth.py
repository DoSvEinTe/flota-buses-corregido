"""
Script para inicializar usuarios y grupos en la aplicación.
Ejecutar con: python setup_auth.py
"""

import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sistema_flota.settings')
django.setup()

from django.contrib.auth.models import User, Group
from django.db import transaction

@transaction.atomic
def create_auth_groups_and_users():
    """Crea los grupos de autenticación y usuarios de prueba"""
    
    # Crear grupos
    admin_group, created = Group.objects.get_or_create(name='Admin')
    usuario_group, created = Group.objects.get_or_create(name='Usuario')
    
    print("✓ Grupos creados/actualizados")
    
    # Crear usuario administrador
    if not User.objects.filter(username='admin').exists():
        admin_user = User.objects.create_superuser(
            username='admin',
            email='admin@flota.local',
            password='admin123',
            first_name='Administrador',
            last_name='Sistema'
        )
        admin_user.groups.add(admin_group)
        print("✓ Usuario ADMIN creado: usuario=admin, contraseña=admin123")
    else:
        print("- Usuario ADMIN ya existe")
    
    # Crear usuario regular
    if not User.objects.filter(username='usuario').exists():
        regular_user = User.objects.create_user(
            username='usuario',
            email='usuario@flota.local',
            password='usuario123',
            first_name='Usuario',
            last_name='Regular'
        )
        regular_user.groups.add(usuario_group)
        print("✓ Usuario USUARIO creado: usuario=usuario, contraseña=usuario123")
    else:
        print("- Usuario USUARIO ya existe")
    
    print("\n✓ Inicialización completada exitosamente")

# Ejecutar
if __name__ == '__main__':
    create_auth_groups_and_users()
