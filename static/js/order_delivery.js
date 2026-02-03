document.addEventListener('DOMContentLoaded', function () {
    const deliveryButton = document.querySelector('');
    const historyButton = document.querySelector('');
    const activeButton = document.querySelector('');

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