document.addEventListener('DOMContentLoaded', function () {
    // Buttons
    const mainOrder = document.querySelectorAll('#orderButton');
    const changeButtons = document.querySelectorAll('#changeButton');
    const closeButton = document.querySelector('.close-popup');

    // Popups
    const registerPopup = document.querySelector('.register-popup');
    const authPopup = document.querySelector('.auth-popup');

    // Forms
    const registerForm = document.querySelector('#register-form')
    const authForm = document.querySelector('#auth-form')

    let isReg = true

    function showNotification(message, isError = false) {
        const notification = document.createElement('div');
        notification.className = 'custom-notification';
        notification.textContent = message;
        notification.style.position = 'fixed';
        notification.style.top = '20px';
        notification.style.right = '20px';
        notification.style.padding = '10px 20px';
        notification.style.backgroundColor = isError ? '#ff4444' : '#4CAF50';
        notification.style.color = 'white';
        notification.style.borderRadius = '5px';
        notification.style.zIndex = '10000';
        notification.style.fontSize = '14px';

        document.body.appendChild(notification);

        setTimeout(() => {
            notification.remove();
        }, 3000);
    }

    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    async function handleRegisterSubmit(event) {
        event.preventDefault();

        const form = event.target;
        const formData = new FormData();
        formData.append('register-name', form.querySelector('input[name="register-name"]').value.trim());
        formData.append('register-surname', form.querySelector('input[name="register-surname"]').value.trim());
        formData.append('register-email', form.querySelector('input[name="register-email"]').value.trim());
        formData.append('register-password', form.querySelector('input[name="register-password"]').value);
        formData.append('register-rep-password', form.querySelector('input[name="register-rep-password"]').value);

        try {
            const response = await fetch('/register', {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken'),
                },
                body: formData
            });

            const contentType = response.headers.get('content-type');
            if (contentType && contentType.includes('application/json')) {
                const data = await response.json();
                if (data.success === 'False' || data.success === false) {
                    showNotification(data.message, true);
                } else if (data.success === 'True' || data.success === true) {
                    showNotification(data.message, false);
                    setTimeout(() => {
                        window.location.href = data.redirect || '/delivery';
                    }, 1000);
                }
            } else {
                if (response.redirected) {
                    window.location.href = response.url;
                }
            }
        } catch (error) {
            console.error('Ошибка:', error);
            showNotification('Ошибка сервера', true);
        }
    }

    async function handleAuthSubmit(event) {
        event.preventDefault();

        const form = event.target;
        const email = form.querySelector('input[name="auth-mail"]').value.trim();
        const password = form.querySelector('input[name="auth-password"]').value;

        if (!email || !password) {
            showNotification('Заполните все поля', true);
            return;
        }

        try {
            const response = await fetch('/auth', {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken'),
                    'Content-Type': 'application/json',
                },
                credentials: 'include',
                body: JSON.stringify({
                    email: email,
                    password: password
                })
            });

            const data = await response.json();

            if (data.success === true || data.success === 'True') {
                showNotification(data.message, false);
                setTimeout(() => {
                    window.location.href = data.redirect;
                }, 1000);
            } else {
                showNotification(data.message, true);
            }
        } catch (error) {
            console.error('Ошибка:', error);
            showNotification('Ошибка сервера', true);
        }
    }

    async function checkAuth() {
        try {
            const response = await fetch('/check-auth', {
                method: 'GET',
                credentials: 'include'
            });
            const data = await response.json();
            return data.authenticated;
        } catch (error) {
            console.error('Ошибка:', error);
            return false;
        }
    }

    // Подключаем обработчики форм
    if (registerForm) registerForm.addEventListener('submit', handleRegisterSubmit);
    if (authForm) authForm.addEventListener('submit', handleAuthSubmit);

    function openPopup() {
        if (isReg) {
            registerPopup.style.display = 'block';
            authPopup.style.display = 'none';
        } else {
            registerPopup.style.display = 'none';
            authPopup.style.display = 'block';
        }
    }

    function closePopup() {
        registerPopup.style.display = 'none';
        authPopup.style.display = 'none';
    }

    mainOrder.forEach(button => {
        button.addEventListener('click', function (event) {
            event.preventDefault();
            isReg = true; // По умолчанию показываем регистрацию
            openPopup();
        });
    });

    registerPopup.addEventListener('click', function (event) {
        if (event.target === registerPopup) {
            closePopup();
        }
    });

    authPopup.addEventListener('click', function (event) {
        if (event.target === authPopup) {
            closePopup();
        }
    });

    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' &&
            (registerPopup.style.display === 'block' || authPopup.style.display === 'block')) {
            closePopup();
        }
    });

    if (closeButton) {
        closeButton.addEventListener('click', function (event) {
            event.preventDefault();
            closePopup();
        });
    }

    changeButtons.forEach(button => {
        button.addEventListener('click', function (event) {
            event.preventDefault();
            isReg = !isReg;
            if (isReg) {
                registerPopup.style.display = 'block';
                authPopup.style.display = 'none';
            } else {
                registerPopup.style.display = 'none';
                authPopup.style.display = 'block';
            }
        });
    });
});