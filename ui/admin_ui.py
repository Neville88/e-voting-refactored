"""Admin dashboard UI. Handlers and theme live in e_voting_console_app."""


def admin_dashboard():
    # Late import so e_voting_console_app is fully loaded (avoids circular import).
    from e_voting_console_app import (
        clear_screen,
        header,
        subheader,
        menu_item,
        prompt,
        error,
        pause,
        THEME_ADMIN,
        THEME_ADMIN_ACCENT,
        RESET,
        BOLD,
        DIM,
        current_user,
        audit_log,
        log_action,
        save_data,
        create_candidate,
        view_all_candidates,
        update_candidate,
        delete_candidate,
        search_candidates,
        create_voting_station,
        view_all_stations,
        update_station,
        delete_station,
        create_position,
        view_positions,
        update_position,
        delete_position,
        create_poll,
        view_all_polls,
        update_poll,
        delete_poll,
        open_close_poll,
        assign_candidates_to_poll,
        view_all_voters,
        verify_voter,
        deactivate_voter,
        search_voters,
        create_admin,
        view_admins,
        deactivate_admin,
        view_poll_results,
        view_detailed_statistics,
        view_audit_log,
        station_wise_results,
    )

    while True:
        clear_screen()
        header("ADMIN DASHBOARD", THEME_ADMIN)
        print(f"  {THEME_ADMIN}  ● {RESET}{BOLD}{current_user['full_name']}{RESET}  {DIM}│  Role: {current_user['role']}{RESET}")

        subheader("Candidate Management", THEME_ADMIN_ACCENT)
        menu_item(1, "Create Candidate", THEME_ADMIN)
        menu_item(2, "View All Candidates", THEME_ADMIN)
        menu_item(3, "Update Candidate", THEME_ADMIN)
        menu_item(4, "Delete Candidate", THEME_ADMIN)
        menu_item(5, "Search Candidates", THEME_ADMIN)

        subheader("Voting Station Management", THEME_ADMIN_ACCENT)
        menu_item(6, "Create Voting Station", THEME_ADMIN)
        menu_item(7, "View All Stations", THEME_ADMIN)
        menu_item(8, "Update Station", THEME_ADMIN)
        menu_item(9, "Delete Station", THEME_ADMIN)

        subheader("Polls & Positions", THEME_ADMIN_ACCENT)
        menu_item(10, "Create Position", THEME_ADMIN)
        menu_item(11, "View Positions", THEME_ADMIN)
        menu_item(12, "Update Position", THEME_ADMIN)
        menu_item(13, "Delete Position", THEME_ADMIN)
        menu_item(14, "Create Poll", THEME_ADMIN)
        menu_item(15, "View All Polls", THEME_ADMIN)
        menu_item(16, "Update Poll", THEME_ADMIN)
        menu_item(17, "Delete Poll", THEME_ADMIN)
        menu_item(18, "Open/Close Poll", THEME_ADMIN)
        menu_item(19, "Assign Candidates to Poll", THEME_ADMIN)

        subheader("Voter Management", THEME_ADMIN_ACCENT)
        menu_item(20, "View All Voters", THEME_ADMIN)
        menu_item(21, "Verify Voter", THEME_ADMIN)
        menu_item(22, "Deactivate Voter", THEME_ADMIN)
        menu_item(23, "Search Voters", THEME_ADMIN)

        subheader("Admin Management", THEME_ADMIN_ACCENT)
        menu_item(24, "Create Admin Account", THEME_ADMIN)
        menu_item(25, "View Admins", THEME_ADMIN)
        menu_item(26, "Deactivate Admin", THEME_ADMIN)

        subheader("Results & Reports", THEME_ADMIN_ACCENT)
        menu_item(27, "View Poll Results", THEME_ADMIN)
        menu_item(28, "View Detailed Statistics", THEME_ADMIN)
        menu_item(29, "View Audit Log", THEME_ADMIN)
        menu_item(30, "Station-wise Results", THEME_ADMIN)

        subheader("System", THEME_ADMIN_ACCENT)
        menu_item(31, "Save Data", THEME_ADMIN)
        menu_item(32, "Logout", THEME_ADMIN)
        print()
        choice = prompt("Enter choice: ")

        if choice == "1":
            create_candidate()
        elif choice == "2":
            view_all_candidates()
        elif choice == "3":
            update_candidate()
        elif choice == "4":
            delete_candidate()
        elif choice == "5":
            search_candidates()
        elif choice == "6":
            create_voting_station()
        elif choice == "7":
            view_all_stations()
        elif choice == "8":
            update_station()
        elif choice == "9":
            delete_station()
        elif choice == "10":
            create_position()
        elif choice == "11":
            view_positions()
        elif choice == "12":
            update_position()
        elif choice == "13":
            delete_position()
        elif choice == "14":
            create_poll()
        elif choice == "15":
            view_all_polls()
        elif choice == "16":
            update_poll()
        elif choice == "17":
            delete_poll()
        elif choice == "18":
            open_close_poll()
        elif choice == "19":
            assign_candidates_to_poll()
        elif choice == "20":
            view_all_voters()
        elif choice == "21":
            verify_voter()
        elif choice == "22":
            deactivate_voter()
        elif choice == "23":
            search_voters()
        elif choice == "24":
            create_admin()
        elif choice == "25":
            view_admins()
        elif choice == "26":
            deactivate_admin()
        elif choice == "27":
            view_poll_results()
        elif choice == "28":
            view_detailed_statistics()
        elif choice == "29":
            view_audit_log()
        elif choice == "30":
            station_wise_results()
        elif choice == "31":
            save_data()
            pause()
        elif choice == "32":
            log_action(audit_log, "LOGOUT", current_user["username"], "Admin logged out")
            save_data()
            break
        else:
            error("Invalid choice.")
            pause()
