%def_enable snapshot

%define _name emoji-copy
%define old_name emoji-selector
# from metadata.json
%define ego_ver 43
%define git_ver %ego_ver
%define beta %nil
%define uuid emoji-copy@felipeftn
%define xdg_name org.gnome.shell.extensions.%_name
%define gettext_domain %_name

%def_enable check

%def_disable bootstrap

Name: gnome-shell-extension-%_name
Version: %ego_ver
Release: alt1

Summary: Emoji Selector for GNOME Shell
Group: Graphical desktop/GNOME
License: GPL-3.0
Url: https://github.com/felipeftn/emoji-copy.git

Vcs: https://github.com/felipeftn/emoji-copy.git

%if_disabled snapshot
Source: %url/-/archive/v%git_ver%beta/%_name-%git_ver%beta.tar.gz
%else
Source: %_name-%git_ver%beta.tar
%endif
Source2: emojis.db
Patch1: %_name-1.1.1-alt-no-lgbt.patch
# switch to local emoji-test.txt from unicode-emoji package
Patch2: %_name-43-alt-parser.patch

BuildArch: noarch

Obsoletes: gnome-shell-extension-%old_name
Conflicts: gnome-shell-extension-%old_name
Provides: gnome-shell-extension-%old_name = %EVR

Requires: gnome-shell >= 45 font(notocoloremoji) sqlite3

%{?_enable_bootstrap:BuildRequires: python3(sqlite3) python3(requests) unicode-emoji}

%description
This GNOME shell extension provides a searchable popup menu displaying
most emojis. Clicking on an emoji copies it to your clipboard.

%prep
%setup -n %_name-%git_ver%beta
%patch1
%patch2

%if_enabled bootstrap
%__python3 build/parser.py
cp %uuid/data/emojis.db %SOURCE2
%else
cp %SOURCE2 %uuid/data/emojis.db
%endif

%build
./update-and-compile-translations.sh

%install
mkdir -p %buildroot%_datadir/{gnome-shell/extensions/%uuid,glib-2.0/schemas,icons/hicolor/symbolic/apps/}
pushd %uuid
cp -ar *.js* *.css data/ handlers/ libs/ \
    %buildroot%_datadir/gnome-shell/extensions/%uuid/
cp -a schemas/*.gschema.xml %buildroot%_datadir/glib-2.0/schemas/
cp -ar locale %buildroot%_datadir/ && rm -f %buildroot/%_datadir/locale/{*.pot*,*/*/*.po*}
cp -a icons/*.svg %buildroot%_iconsdir/hicolor/symbolic/apps/
popd

%find_lang %gettext_domain

%files -f %gettext_domain.lang
%_datadir/gnome-shell/extensions/%uuid/
%_datadir/glib-2.0/schemas/*.gschema.xml
%_iconsdir/hicolor/symbolic/apps/*.svg
%doc README.md

%changelog
* Fri Nov 20 2026 Yuri N. Sedunov <aris@altlinux.org> 43-alt1
- 43

* Sat Nov 07 2026 Yuri N. Sedunov <aris@altlinux.org> 42-alt1
- 42

* Fri Oct 16 2026 Yuri N. Sedunov <aris@altlinux.org> 40-alt1
- 40

* Fri Sep 25 2026 Yuri N. Sedunov <aris@altlinux.org> 38-alt1
- 38 (GNOME 51 supported)

* Fri Jul 31 2026 Yuri N. Sedunov <aris@altlinux.org> 37-alt1
- 37

* Fri Jul 24 2026 Yuri N. Sedunov <aris@altlinux.org> 35-alt1
- 35

* Wed May 06 2026 Yuri N. Sedunov <aris@altlinux.org> 34-alt1
- 34 (GNOME 50 supported)

* Thu Oct 16 2025 Yuri N. Sedunov <aris@altlinux.org> 33-alt1
- 33

* Tue Sep 23 2025 Yuri N. Sedunov <aris@altlinux.org> 31-alt1
- 31

* Tue Aug 26 2025 Yuri N. Sedunov <aris@altlinux.org> 30-alt1
- 30 (GNOME 49 supported)

* Thu Jul 31 2025 Yuri N. Sedunov <aris@altlinux.org> 29-alt1
- 29

* Tue May 06 2025 Yuri N. Sedunov <aris@altlinux.org> 28-alt1
- 28

* Wed Mar 19 2025 Yuri N. Sedunov <aris@altlinux.org> 26-alt2
- updated to v26-1-gf750768 (GNOME 48 supported)

* Thu Feb 20 2025 Yuri N. Sedunov <aris@altlinux.org> 26-alt1
- 26 (v26)

* Thu Oct 03 2024 Yuri N. Sedunov <aris@altlinux.org> 25-alt1
- 25 (v2.2.0-5-g554ed6b)

* Thu Jul 18 2024 Yuri N. Sedunov <aris@altlinux.org> 23-alt1
- 23 (v2.2.0)

* Fri Mar 29 2024 Yuri N. Sedunov <aris@altlinux.org> 22-alt1
- 22 (v1.1.1-30-g1325cc2 from gnome-46 branch)

* Tue Feb 06 2024 Yuri N. Sedunov <aris@altlinux.org> 17-alt1
- 17

* Wed Dec 06 2023 Yuri N. Sedunov <aris@altlinux.org> 14-alt1
- 14
- switched build to EGO release numbering

* Fri Dec 01 2023 Yuri N. Sedunov <aris@altlinux.org> 1.0.1-alt1
- 1.0.1

* Mon Nov 20 2023 Yuri N. Sedunov <aris@altlinux.org> 1.0.0-alt1
- first build for Sisyphus

