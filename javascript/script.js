/* Portfolio behaviour: open/close the case studies, open the one a link points to,
   print every case study open, and copy the email address. No dependencies. */
(() => {
  "use strict";

  const cases = Array.from(document.querySelectorAll("details.case"));
  const toggleAll = document.getElementById("toggle-all");
  const toggleLabel = toggleAll ? toggleAll.querySelector(".toggle-label") : null;

  /* ---- Open all / Close all ----
     Like GOV.UK's "Show all sections": the visible label flips and aria-expanded follows.
     A visually hidden " case studies" suffix completes the button's name. */
  const allOpen = () => cases.length > 0 && cases.every((item) => item.open);

  const syncToggle = () => {
    const open = allOpen();
    toggleLabel.textContent = open ? "Close all" : "Open all";
    toggleAll.setAttribute("aria-expanded", String(open));
  };

  if (toggleAll && toggleLabel && cases.length) {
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
      window.clearTimeout(clearTimer);
      try {
        await navigator.clipboard.writeText(copyButton.dataset.copy);
        copyStatus.textContent = "Address copied";
        clearTimer = window.setTimeout(() => {
          copyStatus.textContent = "";
        }, 4000);
      } catch (error) {
        /* The recovery step stays until the next click. */
        copyStatus.textContent = "Couldn't copy. Select the address and copy it instead.";
      }
    });
  }
})();
