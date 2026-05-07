-- GreenSys — APEX Application Settings
-- Run as application owner in SQL Workshop > SQL Commands
-- OR configure via: Shared Components > Application Settings > Create
--
-- These settings control the widget without redeploying the plugin.

BEGIN
    -- Backend URL: FastAPI service address (internal network)
    apex_app_setting.set_value(
        p_name  => 'GREENSYS_BACKEND_URL',
        p_value => 'http://YOUR-SERVER-IP:8000'
    );

    -- Ticket URL: APEX page for Support ticket creation
    -- Replace APP_ID and page number with your actual Support ticket page
    apex_app_setting.set_value(
        p_name  => 'GREENSYS_TICKET_URL',
        p_value => '/f?p=YOUR_APP_ID:SUPPORT_PAGE_NO:&SESSION.'
    );

    COMMIT;
END;
/

-- Verify:
SELECT setting_name, setting_value
FROM   apex_application_settings
WHERE  setting_name IN ('GREENSYS_BACKEND_URL', 'GREENSYS_TICKET_URL')
ORDER  BY setting_name;
