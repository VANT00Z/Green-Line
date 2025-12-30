console.log('Js is good');

document.addEventListener('DOMContentLoaded', function () {
    const mainOrder = document.querySelectorAll('.order-button');
    const registerPopup = document.querySelector('.register-popup');

    if (!registerPopup || mainOrder.length === 0) {
        console.error('Не найдены необходимые элементы!');
        return;
    }

    // Функция для открытия popup
    function openPopup() {
        registerPopup.style.display = 'block';
    }

    // Функция для закрытия popup
    function closePopup() {
        registerPopup.style.display = 'none';
    }

    // Добавляем обработчик клика на каждую кнопку
    mainOrder.forEach(button => {
        button.addEventListener('click', function (event) {
            event.preventDefault();
            openPopup();
        });
    });

    // Закрытие popup при клике на затемненную область
    registerPopup.addEventListener('click', function (event) {
        // Проверяем, что кликнули именно на фон (сам popup), а не на его содержимое
        if (event.target === registerPopup) {
            closePopup();
        }
    });

    // Закрытие popup при нажатии клавиши Escape
    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && registerPopup.style.display === 'block') {
            closePopup();
        }
    });

    // Если есть кнопка закрытия
    const closeButton = document.querySelector('.close-register-popup');
    if (closeButton) {
        closeButton.addEventListener('click', closePopup);
    }
});