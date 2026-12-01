Name: mate-text-editor-plugins
Version: 1.28.0
Release: alt1

Summary: Additional plugins for the MATE text editor

License: GPL-2.0-or-later AND BSD-3-Clause AND CC-BY-SA-3.0 AND CC0-1.0
Group: Graphical desktop/MATE
Url: https://github.com/mate-desktop/pluma-plugins
# Source-url: https://github.com/mate-desktop/pluma-plugins/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

# Plugins are private modules of the editor.
AutoProv: nopython3

BuildRequires: gcc make mate-common mate-text-editor-devel libgtksourceview4-devel
BuildRequires: libpeas-devel libvte3-gir python3-module-dbus python3-module-pygobject3
BuildRequires: rpm-build-python3 rpm-build-gir yelp-tools /usr/bin/xmllint

%description
Additional plugins for Pluma, the MATE text editor: bookmarks, bracket
completion, code comments, quick highlighting, smart spaces, source code
browser, SyncTeX synchronization, embedded terminal and word completion.

%add_python3_path %_libdir/pluma/plugins

%prep
%setup

%build
%autoreconf
%configure \
    --enable-verify-all \
    --enable-python \
    --disable-static \
    --disable-schemas-compile
%make_build

%install
%makeinstall_std
find %buildroot%_libdir -name '*.la' -delete
%find_lang pluma-plugins --with-gnome --all-name

%files -f pluma-plugins.lang
%doc AUTHORS COPYING NEWS README.md
%_libdir/pluma/plugins/*
%_datadir/pluma/plugins/sourcecodebrowser/
# find_lang does not recognize the hyphenated help locale.
%lang(zh_CN) %_datadir/help/zh-Hans/pluma-plugins/
%_datadir/metainfo/pluma-*.metainfo.xml
%_datadir/glib-2.0/schemas/org.mate.pluma.plugins.*.gschema.xml

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.28.0-alt1
- initial build for Sisyphus (closes: #61478)

