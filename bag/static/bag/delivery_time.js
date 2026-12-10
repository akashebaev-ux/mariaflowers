/* jshint esversion: 6 */

/*
 * Delivery must be at least one hour from now. When the customer picks
 * the earliest available date, times before the earliest available time
 * are blocked. The server checks this again when the form is submitted.
 */
document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".js-delivery-fields").forEach(function (group) {
        const dateInput = group.querySelector(".js-delivery-date");
        const timeInput = group.querySelector(".js-delivery-time");
        const earliestDate = group.dataset.earliestDate;
        const earliestTime = group.dataset.earliestTime;

        if (!dateInput || !timeInput) {
            return;
        }

        function updateTimeLimit() {
            if (dateInput.value === earliestDate) {
                timeInput.min = earliestTime;
            } else {
                timeInput.removeAttribute("min");
            }
        }

        dateInput.addEventListener("change", updateTimeLimit);
        dateInput.addEventListener("input", updateTimeLimit);
        updateTimeLimit();
    });
});
