/* jshint esversion: 6 */

/**
 * Format an amount as whole tenge, e.g. 15000 -> "15 000 ₸".
 * Matches the |tenge template filter.
 */
function formatTenge(amount) {
    const rounded = Math.round(Number(amount) || 0);
    const digits = String(Math.abs(rounded))
        .replace(/\B(?=(\d{3})+(?!\d))/g, " ");

    return `${rounded < 0 ? "-" : ""}${digits} ₸`;
}

window.formatTenge = formatTenge;
