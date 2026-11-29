/* ============================================================
   Enquiry form — client-side validation only.
   No backend is configured. On success the form opens an email
   draft via mailto: and clearly states that nothing was sent.
   To connect a real service later, replace the submit handler's
   mailto block with a fetch() POST to your endpoint and keep
   the same validation and status messaging.
   ============================================================ */

(function () {
  "use strict";

  var form = document.getElementById("enquiryForm");
  if (!form) return;

  var status = document.getElementById("formStatus");
  var contact = (window.ILC_DATA && window.ILC_DATA.contact) || {};

  var rules = {
    fullName: function (value) {
      if (!value.trim()) return "Please enter your full name.";
      if (value.trim().length < 2) return "Please enter at least 2 characters.";
      return "";
    },
    email: function (value) {
      if (!value.trim()) return "Please enter your email address.";
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value.trim())) return "Please enter a valid email address.";
      return "";
    },
    phone: function (value) {
      if (!value.trim()) return "Please enter your contact number.";
      if (!/^[0-9+()\-\s]{7,20}$/.test(value.trim()) || value.replace(/\D/g, "").length < 7) {
        return "Please enter a valid contact number.";
      }
      return "";
    },
    subject: function (value) {
      if (!value.trim()) return "Please enter a subject.";
      return "";
    },
    office: function (value) {
      if (!value) return "Please select an office preference.";
      return "";
    },
    message: function (value) {
      if (!value.trim()) return "Please enter your message.";
      if (value.trim().length < 20) return "Please enter at least 20 characters.";
      return "";
    }
  };

  function fieldOf(input) {
    return input.closest(".field");
  }

  function showError(input, message) {
    var field = fieldOf(input);
    input.setAttribute("aria-invalid", message ? "true" : "false");
    if (field) {
      var error = field.querySelector(".error");
      if (error) error.textContent = message;
    }
  }

  function validate() {
    var firstInvalid = null;
    Object.keys(rules).forEach(function (name) {
      var input = form.elements[name];
      if (!input) return;
      var message = rules[name](input.value || "");
      showError(input, message);
      if (message && !firstInvalid) firstInvalid = input;
    });
    return firstInvalid;
  }

  Object.keys(rules).forEach(function (name) {
    var input = form.elements[name];
    if (!input) return;
    input.addEventListener("blur", function () {
      showError(input, rules[name](input.value || ""));
    });
    input.addEventListener("input", function () {
      if (input.getAttribute("aria-invalid") === "true") {
        showError(input, rules[name](input.value || ""));
      }
    });
  });

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var firstInvalid = validate();

    if (firstInvalid) {
      if (status) {
        status.textContent = "Please correct the highlighted fields before continuing.";
        status.hidden = false;
      }
      firstInvalid.focus();
      return;
    }

    var name = form.elements.fullName.value.trim();
    var email = form.elements.email.value.trim();
    var phone = form.elements.phone.value.trim();
    var subject = form.elements.subject.value.trim();
    var office = form.elements.office.value;
    var message = form.elements.message.value.trim();

    var body = [
      "Full Name: " + name,
      "Email: " + email,
      "Contact Number: " + phone,
      "Office Preference: " + office,
      "",
      message,
      "",
      "This draft was composed on the Iustitia Law Chambers LLP website enquiry form."
    ].join("\n");

    var mailto = "mailto:" + (contact.email || "") +
      "?subject=" + encodeURIComponent("Website Enquiry — " + subject) +
      "&body=" + encodeURIComponent(body);

    if (status) {
      status.innerHTML = "Thank you, " + window.ILC.esc(name) + ". Your email application will now open with a draft of your enquiry. " +
        "<strong>Nothing has been sent automatically.</strong> Review and send the draft in your email application. " +
        "If it does not open, write to <a href='" + mailto + "'>" + window.ILC.esc(contact.email || "") + "</a>. " +
        "For general information only — submitting this form does not create an advocate-client relationship.";
      status.hidden = false;
    }

    window.location.href = mailto;
  });
})();
