document.addEventListener('DOMContentLoaded', function () {
    const deliveryButton = document.querySelector('#open-order-popup');
    const historyButton = document.querySelector('#open-history-popup');
    const activeButton = document.querySelector('#open-active-popup');
    const closeButton = document.querySelector('.close-popup');

    // open funcs
    function openDeliveryPopup() {
        deliveryButton.style.display = 'block';
        closeHistoryPopup();
        closeActivePopup();
    }
    function openHistoryPopup() {
        historyButton.style.display = 'block';
        closeDeliveryPopup();
        closeActivePopup();
    }
    function openActivePopup() {
        activeButton.style.display = 'block';
        closeDeliveryPopup();
        closeHistoryPopup();
    }

    // close funcs
    function closeDeliveryPopup() {
        deliveryButton.style.display = 'none'
    }
    function closeHistoryPopup() {
        historyButton.style.display = 'none'
    }
    function closeActivePopup() {
        activeButton.style.display = 'none'
    }
    document.addEventListener('keydown', function (event) {
        if (event.key == 'Escape') {
            closeDeliveryPopup();
            closeHistoryPopup();
            closeActivePopup();
        }
    });
})