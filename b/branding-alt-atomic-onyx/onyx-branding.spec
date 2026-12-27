# If you want to suggest changes, please send PR on
# https://altlinux.space/alt-atomic/onyx-branding

%define _unpackaged_files_terminate_build 1

%define brand alt
%define theme atomic
%define variant onyx
%define altbranch sisyphus
%define flavour %brand-%theme
%define flavour_onyx %flavour-onyx
%define pname ALT Atomic Onyx
%define bugtracker https://altlinux.space/alt-atomic/onyx/issues
%define docpage https://alt-atomic.org/

Name: branding-alt-atomic-onyx
Version: 20261227.1
Release: alt1

# ptyxis doesn't support i586
ExcludeArch: i586

Group: Graphics
Summary: System/Base
License: GPL-3.0-or-later
URL: https://alt-atomic.org/
VCS: https://altlinux.space/alt-atomic/onyx-branding.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-branding
BuildRequires(pre): rpm-macros-ready-set
BuildRequires: meson
BuildRequires: pkgconfig(libready-set-0.15)

%description
%summary.

%package release
Summary: %pname release files
Group: System/Configuration/Other

BuildArch: noarch

Requires: alt-atomic-icons
Requires: pam-limits-off
Requires: alt-os-release
Provides: system-release = %EVR
Provides: altlinux-release = %EVR
Provides: altlinux-release-%theme = %EVR
Conflicts: altlinux-release-%altbranch
%branding_add_conflicts %flavour_onyx release

%description release
%summary.

%package gnome-settings
Summary: %pname settings for GNOME
Group: Graphical desktop/GNOME

Requires: ptyxis
Requires: gnome-shell-extension-appindicator
Requires: gnome-shell-extension-clipboard-indicator
Requires: nautilus-open-any-terminal
Requires: dconf
Requires: %name-graphics = %EVR
Requires(post): libgio
Conflicts: branding-simply-linux-system-settings
%branding_add_conflicts %flavour_onyx gnome-settings

%description gnome-settings
%summary.

%package bootsplash
Summary: Theme for splash animations during bootup
Group: System/Configuration/Boot and Init

BuildArch: noarch

Requires: plymouth-theme-%theme
%branding_add_conflicts %flavour_onyx bootsplash

%description bootsplash
This package contains graphics for boot process for %pname
(needs console splash screen enabled).

%package graphics
Summary: This package contains some graphics for %pname design
Group: Graphics

BuildArch: noarch

Requires: icon-theme-alt-atomic-onyx
Requires: wallpapers-alt-atomic-gnome

%branding_add_conflicts %flavour_onyx graphics

%description graphics
%summary.

%package ready-set
Summary: This package contains ready-set config
Group: Other

Requires: ready-set-gdm
Requires: ready-set-plugin-language
Requires: ready-set-plugin-license-agreement
Requires: ready-set-plugin-keyboard
Requires: ready-set-plugin-network
Requires: ready-set-plugin-privacy
Requires: ready-set-plugin-date-and-time
Requires: ready-set-plugin-software
Requires: ready-set-plugin-user-passwdqc
Requires: ready-set-plugin-atomic-finalize

%branding_add_conflicts %flavour_onyx ready-set

%description ready-set
%summary.

%prep
%setup

%build
%meson \
  -Dname='%pname' \
  -Dpretty_name='%pname' \
  -Dtheme=%theme \
  -Dbranch=%altbranch \
  -Dbrand=%brand \
  -Dhomepage=%url \
  -Dbugtracker=%bugtracker \
  -Dflavour=%flavour \
  -Ddocpage=%docpage \
  -Dvariant_id=%variant \
  -Dversion=%version
%meson_build

%install
%meson_install
%find_lang %variant-branding

%post bootsplash
[ "$1" -eq 1 ] || exit 0
plymouth-set-default-theme %theme

%files release
%_sysconfdir/*-release
%_prefix/lib/os-release

%files bootsplash

%files graphics

%files ready-set -f %variant-branding.lang
%__ready_set_datadir/config
%__ready_set_datadir/software/sources.d/flathub.yml

%files gnome-settings
%_sysconfdir/dconf/db/default.d/50_org.altlinux.Atomic.Onyx
%_datadir/glib-2.0/schemas/*.override

%changelog
* Sun Dec 27 2026 Vladimir Romanov <rirusha@altlinux.org> 20261227.1-alt1
- Fixed `ID` field at `os-release` file.

* Sun Dec 27 2026 Vladimir Romanov <rirusha@altlinux.org> 20261227-alt1
- Dropped deprecated override.
- Put in order app lists.

* Sun Oct 25 2026 Vladimir Romanov <rirusha@altlinux.org> 20261025-alt1
- Changed ID to appstream version.

* Sat Oct 24 2026 Vladimir Romanov <rirusha@altlinux.org> 20261024-alt1
- Updated for ready-set 0.15.

* Mon Oct 19 2026 Vladimir Romanov <rirusha@altlinux.org> 20261019-alt1
- Changed some data for appstream competability.

* Sun Oct 18 2026 Vladimir Romanov <rirusha@altlinux.org> 20261018-alt1
- Fixed package URL with os-release HOME_URL.

* Wed Sep 09 2026 Vladimir Romanov <rirusha@altlinux.org> 20260909-alt1
- Dropped language step.

* Mon Sep 07 2026 Vladimir Romanov <rirusha@altlinux.org> 20260907-alt1
- Updated for ready-set 0.14.
- Added `license-agreement` plugin to ready-set config.

* Sun Sep 06 2026 Vladimir Romanov <rirusha@altlinux.org> 20260906-alt1
- Dropped `user.with-root` context var at ready-set config.

* Sun Aug 30 2026 Vladimir Romanov <rirusha@altlinux.org> 20260830-alt1
- Updated URLs.
- Added additional `ID_LIKE`.
- Change OS vendor data.

* Wed Aug 12 2026 Vladimir Romanov <rirusha@altlinux.org> 20260812-alt1
- Fixed ready-set pkgconfig version.

* Tue Aug 04 2026 Vladimir Romanov <rirusha@altlinux.org> 20260804-alt1
- Added privacy step to ready-set.

* Sat Aug 01 2026 Vladimir Romanov <rirusha@altlinux.org> 20260801-alt1
- Update for ready-set = 0.11.1.
- Added software,date-and-time,network plugins.

* Mon Jul 20 2026 Vladimir Romanov <rirusha@altlinux.org> 20260720-alt1
- Added ready-set config subpackage.

* Mon May 18 2026 Vladimir Romanov <rirusha@altlinux.org> 20260518-alt1
- Fixed bugtracker link.

* Wed Apr 01 2026 Vladimir Romanov <rirusha@altlinux.org> 20260401-alt1
- Added requires on ptyxis in gnome-settings subpackage.
- Added ExcludeArch for i586 (because of ptyxis).

* Fri Mar 13 2026 Vladimir Romanov <rirusha@altlinux.org> 20260313-alt1
- Replaced alt-atomic-icons with icon-theme-alt-atomic-onyx in graphics.

* Thu Mar 12 2026 Vladimir Romanov <rirusha@altlinux.org> 20260312-alt1
- Cleaned requires.
- Added requires on wallpapers-alt-atomic-gnome.
- Changed settings, move input-sources to image.
- Added flathub.alt-gnome.ru to gnome-software whitelist.
- Replaced req on pam-limits-desktop with pam-limits-off.

* Thu Sep 25 2025 Vladimir Vaskov <rirusha@altlinux.org> 20250925-alt1
- A more accurate ID was used in the release file.

* Tue Sep 02 2025 Vladimir Vaskov <rirusha@altlinux.org> 20250902-alt1
- Fixed typo in VARIANT and VARIANT_ID.
- Fixed version date (now it 2025 year).
- Whitelisted dl.flathub.org.
- Removed Ptyxis default settings.
- Fixed vendor in os-release, thx to David Sultaniiazov <x1z53@alt-gnome.ru>.

* Mon Aug 25 2025 Vladimir Vaskov <rirusha@altlinux.org> 20240825-alt1
- Added more fields to os-release:
  + ID_LIKE;
  + RELEASE_TYPE;
  + DOCUMENTATION_URL;
  + BUG_REPORT_URL;
  + VENDOR_NAME;
  + VENDOR_URL;
  + DEFAULT_HOSTNAME;
  + VARIANT;
  + VARIANT_ID.

* Fri Aug 22 2025 Vladimir Vaskov <rirusha@altlinux.org> 20240822-alt1
- Initial build.
