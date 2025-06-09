frappe.listview_settings['Consignment'] = {
  onload(listview) {
    // Wait for DOM to render, then hide the sidebar
    setTimeout(() => {
      const sidebar = document.querySelector('.layout-side-section');
      if (sidebar) {
        sidebar.style.display = 'none';
      }
    }, 500);
  }
};
