function otevrit(co)
{
    seed=Math.round(Math.random()*1000);
    window.open("http://um.mendelu.cz/webwork2/render_rpc?&answersSubmitted=0&sourceFilePath="+co+"&problemSeed="+seed+"&displayMode=MathJax&courseID=daemon&user=demon&passwd=demonek&outputformat=simpleM&language=cs_CZ", "_blank");
};

/* document.onload = function(){
	document.querySelector(".bd-toc").classList.remove("show");
    }; */

// Tlacitko praveho panelu: na sirokem displeji panel skryje nebo ukaze.
// Na uzsim displeji se nic nemeni, panel otevre sablona jako okno.
document.addEventListener("click", function(e){
    if (!e.target.closest(".secondary-toggle")) return;
    if (!window.matchMedia("(min-width: 1200px)").matches) return;
    const panel = document.querySelector("#pst-secondary-sidebar");
    if (!panel) return;
    e.preventDefault();
    e.stopPropagation();
    panel.classList.toggle("pravy-panel-skryty");
}, true);

/* Sbalitelne kapitoly. V Markdownu staci pod nadpis napsat <div class="sbalit"></div>.
   Atribut hidden="until-found" dovoli prohlizeci najit text i ve sbalene casti. */
document.addEventListener("DOMContentLoaded", function () {
    const casti = [];
    document.querySelectorAll("section > .sbalit").forEach(function (znacka) {
        const sekce = znacka.parentElement;
        const nadpis = sekce.querySelector(":scope > h2, :scope > h3, :scope > h4");
        if (!nadpis) return;
        const obsah = document.createElement("div");
        obsah.id = sekce.id + "-obsah";
        while (nadpis.nextSibling) obsah.appendChild(nadpis.nextSibling);
        sekce.appendChild(obsah);
        const tlacitko = document.createElement("button");
        tlacitko.type = "button";
        tlacitko.className = "sbalit-tlacitko";
        tlacitko.setAttribute("aria-controls", obsah.id);
        nadpis.appendChild(tlacitko);
        function nastav(otevreno) {
            if (otevreno) obsah.removeAttribute("hidden");
            else obsah.setAttribute("hidden", "until-found");
            tlacitko.setAttribute("aria-expanded", otevreno);
            tlacitko.textContent = otevreno ? "Sbalit" : "Rozbalit";
        }
        tlacitko.addEventListener("click", function () { nastav(obsah.hasAttribute("hidden")); });
        obsah.addEventListener("beforematch", function () { nastav(true); });
        casti.push({sekce: sekce, obsah: obsah, nastav: nastav});
        nastav(false);
    });
    if (!casti.length) return;
    function podleAdresy(hash) {
        const cil = hash && document.getElementById(decodeURIComponent(hash.slice(1)));
        if (!cil) return;
        casti.forEach(function (c) { if (c.sekce.contains(cil)) c.nastav(true); });
        cil.scrollIntoView();
    }
    podleAdresy(location.hash);
    window.addEventListener("hashchange", function () { podleAdresy(location.hash); });
    document.addEventListener("click", function (u) {
        const a = u.target.closest('a[href^="#"]');
        if (a) podleAdresy(a.hash);
    });
    let sbalene = [];
    window.addEventListener("beforeprint", function () {
        sbalene = casti.filter(function (c) { return c.obsah.hasAttribute("hidden"); });
        sbalene.forEach(function (c) { c.nastav(true); });
    });
    window.addEventListener("afterprint", function () { sbalene.forEach(function (c) { c.nastav(false); }); });
});
