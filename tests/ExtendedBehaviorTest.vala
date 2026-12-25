// Windows on a session without the Pantheon shell protocol (here X11): every request has to be refused with a
// warning rather than crash the app that made it

private class ShellWindow : Gtk.Window, PantheonWayland.ExtendedBehavior {}

delegate void Request (ShellWindow window);

static void refused (ShellWindow window, string what, Request request) {
    Test.expect_message (null, LogLevelFlags.LEVEL_WARNING, "*" + what + "*connect_to_shell*");
    request (window);
    Test.assert_expected_messages ();
}

static void all_requests_refused (ShellWindow window) {
    refused (window, "set above", (w) => w.set_keep_above ());
    refused (window, "make centered", (w) => w.make_centered ());
    refused (window, "Couldn't focus", (w) => w.focus ());
    refused (window, "make modal", (w) => w.make_modal (true));
    refused (window, "monitor label", (w) => w.make_monitor_label (0));
}

static void before_connecting () {
    var window = new ShellWindow ();
    window.present ();
    all_requests_refused (window);
    window.destroy ();
}

static void connecting_without_the_shell () {
    var window = new ShellWindow ();
    window.present ();
    // Returns quietly, and leaves nothing behind for later requests to use
    window.connect_to_shell ();
    assert_null (window.get_data<void*> ("-pantheon-wayland-extended-behavior"));
    all_requests_refused (window);
    window.destroy ();
}

public static int main (string[] args) {
    // The point is a display that is not Wayland
    Gdk.set_allowed_backends ("x11");
    if (!Gtk.init_check ()) {
        return 77;
    }

    Test.init (ref args);
    Log.set_always_fatal (LogLevelFlags.LEVEL_ERROR | LogLevelFlags.LEVEL_CRITICAL);
    Test.add_func ("/extended-behavior/before-connecting", before_connecting);
    Test.add_func ("/extended-behavior/no-shell", connecting_without_the_shell);
    return Test.run ();
}
