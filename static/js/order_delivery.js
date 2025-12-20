document.addEventListener('DOMContentLoaded', function () {
    const orderButtons = document.querySelectorAll('.order-button');
    const orderPopup = document.querySelector('.order-popup');

    if (!orderPopup || orderButtons.length === 0) {
        console.error('Не найдены необходимые элементы!');
        return;
    }

    // Функция для открытия popup
    function openPopup() {
        orderPopup.style.display = 'block';
    }

    // Функция для закрытия popup
    function closePopup() {
        orderPopup.style.display = 'none';
    }

    // Добавляем обработчик клика на каждую кнопку
    orderButtons.forEach(button => {
        button.addEventListener('click', function(event) {
            event.preventDefault();
            openPopup();
        });
    });

    // Закрытие popup при клике на затемненную область
    orderPopup.addEventListener('click', function (event) {
        // Проверяем, что кликнули именно на фон (сам popup), а не на его содержимое
        if (event.target === orderPopup) {
            closePopup();
        }
    });

    // Закрытие popup при нажатии клавиши Escape
    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && orderPopup.style.display === 'block') {
            closePopup();
        }
    });

    // Если есть кнопка закрытия
    const closeButton = document.querySelector('.close-order-popup');
    if (closeButton) {
        closeButton.addEventListener('click', closePopup);
    }
});


document.addEventListener('DOMContentLoaded', function () {

    // Popup История
    const storyButton = document.querySelectorAll('.story-button');
    const storyPopup = document.querySelector('.story-popup');
    const closeStoryButton = document.querySelector('.close-story-popup');

    if (!storyPopup || storyButton.length === 0) {
        console.error('Не найдены необходимые элементы для popup истории!');
        return;
    }

    // Функция для открытия popup
    function openPopup() {
        storyPopup.style.display = 'block';
    }

    // Функция для закрытия popup
    function closePopup() {
        storyPopup.style.display = 'none';
    }

    // Добавляем обработчик клика на каждую кнопку
    storyButton.forEach(button => {
        button.addEventListener('click', function(event) {
            event.preventDefault();
            openPopup();
        });
    });

    // Закрытие popup при клике на затемненную область
    storyPopup.addEventListener('click', function (event) {
        // Проверяем, что кликнули именно на фон (сам popup), а не на его содержимое
        if (event.target === storyPopup) {
            closePopup();
        }
    });

    // Закрытие popup при нажатии клавиши Escape
    document.addEventListener('keydown', function (event) {
        if (event.key === 'Escape' && storyPopup.style.display === 'block') {
            closePopup();
        }
    });

    if (closeStoryButton) {
        closeStoryButton.addEventListener('click', closePopup);
    }
});