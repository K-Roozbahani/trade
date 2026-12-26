
document.addEventListener("DOMContentLoaded", function () {
    const sidebar = document.getElementById("sidebar");
    const sidebarToggle = document.getElementById("sidebarToggle");

    // Toggle Sidebar
    if (sidebar && sidebarToggle) {
        sidebarToggle.addEventListener("click", function () {
            sidebar.classList.toggle("open");
        });

        // Close Sidebar when clicking outside
        document.addEventListener("click", function (event) {
            const clickedInsideSidebar = sidebar.contains(event.target);
            const clickedToggle = sidebarToggle.contains(event.target);

            if (
                window.innerWidth <= 768 &&
                sidebar.classList.contains("open") &&
                !clickedInsideSidebar &&
                !clickedToggle
            ) {
                sidebar.classList.remove("open");
            }
        });

        // Close Sidebar with Escape
        document.addEventListener("keydown", function (event) {
            if (event.key === "Escape") {
                sidebar.classList.remove("open");
            }
        });

        // Reset Sidebar state when resizing to desktop
        window.addEventListener("resize", function () {
            if (window.innerWidth > 768) {
                sidebar.classList.remove("open");
            }
        });
    }

    // Close Messages
    document.querySelectorAll(".message-close").forEach(function (button) {
        button.addEventListener("click", function () {
            const message = button.closest(".message");

            if (message) {
                message.remove();
            }
        });
    });

    // Active Navigation Link
    const currentPath = window.location.pathname;

    document.querySelectorAll(".sidebar-nav .nav-link").forEach(function (link) {
        const linkPath = new URL(link.href, window.location.origin).pathname;

        if (
            linkPath === currentPath ||
            (linkPath !== "/" && currentPath.startsWith(linkPath))
        ) {
            link.classList.add("active");
        }
    });
});
