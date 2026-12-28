
Name:           oculus-pantheon-wayland
Version:        9.0.0
Release:        %autorelease -b 3
Summary:        Client library for the Pantheon Wayland protocols
License:        LGPL-3.0-or-later AND LGPL-2.1-or-later AND GPL-3.0-or-later
URL:            https://github.com/oculus-desktop/oculus-pantheon-wayland
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  dbus-daemon
BuildRequires:  xorg-x11-server-Xvfb
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(gtk4-wayland)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-scanner)

%description
A library that lets GTK 4 apps use the Wayland protocols of the Oculus Desktop
compositor, such as placing a window as a panel.

It originated at elementary OS (https://github.com/elementary/pantheon-wayland)
and is now maintained by Oculus Desktop.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers, bindings and pkg-config file of %{name}.

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install

%check
xvfb-run -a dbus-run-session -- meson test -C %{_vpath_builddir} --print-errorlogs

%files
%license COPYING
%{_libdir}/girepository-1.0/PantheonWayland-1.typelib
%{_libdir}/libpantheon-wayland.so.9
%{_libdir}/libpantheon-wayland.so.9.0.0

%files devel
%{_includedir}/pantheon-wayland-1/
%{_libdir}/libpantheon-wayland.so
%{_libdir}/pkgconfig/pantheon-wayland-1.pc
%{_datadir}/gir-1.0/PantheonWayland-1.gir
%{_datadir}/vala/vapi/pantheon-wayland-1.deps
%{_datadir}/vala/vapi/pantheon-wayland-1.vapi

%changelog
%autochangelog
