/*!
 * 1-bit — a two-colour theme for SugarCube 2
 * https://github.com/chandlertee/sugarcube-theme-1bit
 * MIT License · Chandler Thompson
 *
 * Optional. Adds a Theme option (Auto / Dark / Light) to SugarCube's
 * built-in Settings dialog. Without this file the theme follows the
 * player's OS light/dark preference.
 */
(function () {
	"use strict";

	var NAME = "1bitTheme";
	var root = document.documentElement;

	function apply(value) {
		var mode = String(value || "Auto").toLowerCase();
		if (mode === "dark" || mode === "light") {
			root.setAttribute("data-1bit-theme", mode);
		}
		else {
			root.removeAttribute("data-1bit-theme");
		}
	}

	Setting.addList(NAME, {
		label    : "Theme",
		desc     : "Auto follows your system setting.",
		list     : ["Auto", "Dark", "Light"],
		default  : "Auto",
		onInit   : function (setting) { apply(setting.value); },
		onChange : function (setting) { apply(setting.value); }
	});
})();
