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
