document.addEventListener('DOMContentLoaded', function() {
    // Находим все кнопки с классом order-button
    const orderButtons = document.querySelectorAll('.order-button');
    console.log('Найдено кнопок:', orderButtons.length); // Проверка 2
    
    // Находим popup
    const orderPopup = document.querySelector('.order-popup');
    console.log('Popup найден:', orderPopup); // Проверка 3
    
    if (!orderPopup || orderButtons.length === 0) {
        console.error('Не найдены необходимые элементы!');
        return;
    }
    
    // Функция для открытия popup
    function openPopup() {
        orderPopup.style.display = 'block';
        // Блокируем прокрутку страницы
        document.body.style.overflow = 'hidden';
    }
    
    // Функция для закрытия popup
    function closePopup() {
        orderPopup.style.display = 'none';
        // Возвращаем прокрутку страницы
        document.body.style.overflow = 'auto';
    }
    
    // Добавляем обработчик клика на каждую кнопку
    orderButtons.forEach(button => {
        button.addEventListener('click', openPopup);
    });
    
    // Закрытие popup при клике на затемненную область
    orderPopup.addEventListener('click', function(event) {
        // Проверяем, что кликнули именно на фон (сам popup), а не на его содержимое
        if (event.target === orderPopup) {
            closePopup();
        }
    });
    
    // Закрытие popup при нажатии клавиши Escape
    document.addEventListener('keydown', function(event) {
        if (event.key === 'Escape' && orderPopup.style.display === 'block') {
            closePopup();
        }
    });

    // Если есть кнопка закрытия
    const closeButton = document.querySelector('.close-popup');
    if (closeButton) {
        closeButton.addEventListener('click', closePopup);
    }
});