from django.contrib.auth.models import User, Group, Permission
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

def setup_user(request):
    group, created = Group.objects.get_or_create(name='SuperUsersGroup')
    all_permissions = Permission.objects.all()
    group.permissions.set(all_permissions)
    group.save()

    username = 'testuser'
    password = '12345'
    user, created = User.objects.get_or_create(username=username)
    if created:
        user.set_password(password)
        user.save()

    user.groups.add(group)
    user.save()

    user_auth = authenticate(username=username, password=password)
    if user_auth is not None:
        login(request, user_auth)
        print(f"Пользователь {username} вошел в систему.")
        print("Права пользователя:")
        for perm in user_auth.get_all_permissions():
            print(f" - {perm}")
    else:
        print("Неверный логин или пароль.")


    logout(request)
    print(f"Пользователь {username} вышел из системы.")

    return render(request, 'basic.html', {'username': username})










