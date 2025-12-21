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

// Popup Активные заказы
document.addEventListener('DOMContentLoaded', function() {
    const activeButton = document.querySelectorAll('.active-button');
    const activePopup = document.querySelector('.active-popup');
    const closeActiveButton = document.querySelector('.close-active-popup');

    if (!activePopup || activeButton.length === 0) {
        return;
    }

    function openActivePopup() {
        activePopup.style.display = 'block';
    }

    function closeActivePopup() {
        activePopup.style.display = 'none';
    }

    activeButton.forEach(button => {
        button.addEventListener('click', function(event) {
            event.preventDefault();
            openActivePopup();
        });
    });

    activePopup.addEventListener('click', function(event) {
        if (event.target === activePopup) {
            closeActivePopup();
        }
    });

    document.addEventListener('keydown', function(event) {
        if (event.key === 'Escape' && activePopup.style.display === 'block') {
            closeActivePopup();
        }
    });

    if (closeActiveButton) {
        closeActiveButton.addEventListener('click', closeActivePopup);
    }
});

// Функционал для выбора материалов и расчета стоимости
document.addEventListener('DOMContentLoaded', function() {
    const materialCards = document.querySelectorAll('.material-card');
    const quantityInputs = document.querySelectorAll('.quantity-input');
    const totalPriceElement = document.getElementById('total-price');
    
    // Обработка клика на карточку материала
    materialCards.forEach(card => {
        card.addEventListener('click', function(e) {
            if (e.target.classList.contains('quantity-input')) {
                return; // Не переключаем выделение при клике на input
            }
            const input = card.querySelector('.quantity-input');
            input.focus();
            updateTotalPrice();
        });
    });
    
    // Обработка изменения количества
    quantityInputs.forEach(input => {
        input.addEventListener('input', function() {
            const card = this.closest('.material-card');
            if (this.value > 0) {
                card.classList.add('selected');
            } else {
                card.classList.remove('selected');
            }
            updateTotalPrice();
        });
        
        input.addEventListener('focus', function() {
            this.closest('.material-card').classList.add('selected');
        });
    });
    
    // Функция расчета общей стоимости
    function updateTotalPrice() {
        let total = 0;
        quantityInputs.forEach(input => {
            const quantity = parseFloat(input.value) || 0;
            const price = parseFloat(input.dataset.price) || 0;
            total += quantity * price;
        });
        
        if (totalPriceElement) {
            totalPriceElement.textContent = total.toFixed(2) + ' ₽';
        }
    }
    
    // Инициализация расчета при загрузке
    updateTotalPrice();
});

// Функция отправки заказа
function submitOrder() {
    const name = document.querySelector('.order-name').value;
    const surname = document.querySelector('.order-surname').value;
    const address = document.querySelector('.order-adress').value;
    const additionalInfo = document.querySelector('.order-ex').value;
    
    // Проверка обязательных полей
    if (!name || !surname || !address) {
        alert('Пожалуйста, заполните все обязательные поля!');
        return;
    }
    
    // Сбор данных о материалах
    const materials = [];
    document.querySelectorAll('.material-card').forEach(card => {
        const input = card.querySelector('.quantity-input');
        const quantity = parseFloat(input.value) || 0;
        if (quantity > 0) {
            materials.push({
                type: card.dataset.material,
                quantity: quantity,
                price: parseFloat(input.dataset.price)
            });
        }
    });
    
    if (materials.length === 0) {
        alert('Пожалуйста, выберите хотя бы один материал!');
        return;
    }
    
    // Здесь можно добавить отправку данных на сервер
    alert('Заказ успешно оформлен! Мы свяжемся с вами в ближайшее время.');
    
    // Закрытие popup
    document.querySelector('.order-popup').style.display = 'none';
    
    // Очистка формы
    document.querySelector('.order-name').value = '';
    document.querySelector('.order-surname').value = '';
    document.querySelector('.order-adress').value = '';
    document.querySelector('.order-ex').value = '';
    document.querySelectorAll('.quantity-input').forEach(input => {
        input.value = '';
        input.closest('.material-card').classList.remove('selected');
    });
    document.getElementById('total-price').textContent = '0 ₽';
}