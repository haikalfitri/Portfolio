/* Portfolio behaviour: open/close the case studies, open the one a link points to,
   print every case study open, and copy the email address. No dependencies. */
(() => {
  "use strict";

  const cases = Array.from(document.querySelectorAll("details.case"));
  const toggleAll = document.getElementById("toggle-all");

  /* ---- Open all / Close all ---- */
  const allOpen = () => cases.length > 0 && cases.every((item) => item.open);

  const syncToggle = () => {
    const open = allOpen();
    toggleAll.textContent = open ? "Close all" : "Open all";
    toggleAll.setAttribute("aria-expanded", String(open));
  };

  if (toggleAll && cases.length) {
    toggleAll.hidden = false;
    toggleAll.setAttribute("aria-controls", cases.map((item) => item.id).join(" "));
    toggleAll.addEventListener("click", () => {
      const open = !allOpen();
      cases.forEach((item) => {
        item.open = open;
      });
      syncToggle();
    });
    cases.forEach((item) => item.addEventListener("toggle", syncToggle));
    syncToggle();
  }

  /* ---- A link to #case-id opens that case study ---- */
  const openFromHash = () => {
    let id = "";
    try {
      id = decodeURIComponent(window.location.hash.slice(1));
    } catch (error) {
      return;
    }
    if (!id) return;
    const target = document.getElementById(id);
    if (target && target.matches("details.case")) {
      target.open = true;
    }
  };

  openFromHash();
  window.addEventListener("hashchange", openFromHash);

  /* ---- Printing gives the full CV: every case study open, then put back ---- */
  let openBeforePrint = null;

  window.addEventListener("beforeprint", () => {
    openBeforePrint = cases.map((item) => item.open);
    cases.forEach((item) => {
      item.open = true;
    });
  });

  window.addEventListener("afterprint", () => {
    if (!openBeforePrint) return;
    cases.forEach((item, index) => {
      item.open = openBeforePrint[index];
    });
    openBeforePrint = null;
  });

  /* ---- Copy the email address ---- */
  const copyButton = document.querySelector("[data-copy]");
  const copyStatus = document.querySelector(".copy-status");

  if (copyButton && copyStatus && navigator.clipboard && window.isSecureContext) {
    let clearTimer = 0;
    copyButton.hidden = false;
    copyButton.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(copyButton.dataset.copy);
        copyStatus.textContent = "Address copied";
      } catch (error) {
        copyStatus.textContent = "Couldn't copy. Select the address and copy it instead.";
      }
      window.clearTimeout(clearTimer);
      clearTimer = window.setTimeout(() => {
        copyStatus.textContent = "";
      }, 4000);
    });
  }
})();
