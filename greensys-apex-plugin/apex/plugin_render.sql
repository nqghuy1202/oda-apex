-- GreenSys Widget — Oracle APEX Region Plugin Render Procedure
-- File: greensys-apex-plugin/apex/plugin_render.sql
--
-- Steps to register in APEX Builder:
--   1. Shared Components > Plug-ins > Create
--   2. Type: Region, Internal Name: COM.GREENSYS.WIDGET
--   3. Source: paste this procedure body
--   4. File URLs: upload greensys-widget.js and greensys-widget.css
--      Set File Prefix in plugin settings

CREATE OR REPLACE PROCEDURE greensys_render_widget (
    p_region              IN apex_plugin.t_region,
    p_plugin              IN apex_plugin.t_plugin,
    p_is_printer_friendly IN BOOLEAN
) AS
    l_backend_url VARCHAR2(4000);
    l_ticket_url  VARCHAR2(4000);
    l_apex_user   VARCHAR2(255);
    l_init_js     VARCHAR2(4000);
BEGIN
    -- Read Application Settings (configure via Shared Components > App Settings)
    BEGIN
        l_backend_url := apex_app_setting.get_value(p_name => 'GREENSYS_BACKEND_URL');
    EXCEPTION WHEN OTHERS THEN
        l_backend_url := 'http://localhost:8000';
    END;

    BEGIN
        l_ticket_url := apex_app_setting.get_value(p_name => 'GREENSYS_TICKET_URL');
    EXCEPTION WHEN OTHERS THEN
        l_ticket_url := '/f?p=' || apex_application.g_flow_id || ':SUPPORT:' || apex_application.g_instance;
    END;

    l_apex_user := v('APP_USER');

    -- Load plugin JS and CSS files
    apex_javascript.add_library(
        p_name           => 'greensys-widget.js',
        p_directory      => p_plugin.file_prefix,
        p_skip_extension => FALSE
    );

    apex_css.add_file(
        p_name           => 'greensys-widget.css',
        p_directory      => p_plugin.file_prefix,
        p_skip_extension => FALSE
    );

    -- Initialize widget on page load
    l_init_js := 'GreenSysWidget.init({' ||
        'backendUrl:' || apex_javascript.add_value(l_backend_url, FALSE) || ',' ||
        'ticketUrl:'  || apex_javascript.add_value(l_ticket_url,  FALSE) || ',' ||
        'apexUser:'   || apex_javascript.add_value(l_apex_user,   FALSE) ||
    '});';

    apex_javascript.add_onload_code(p_code => l_init_js);
END greensys_render_widget;
/
