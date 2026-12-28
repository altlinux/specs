%define _unpackaged_files_terminate_build 1
# gpoa/ is installed to sitelib but code uses bare imports (import gpt.gpt)
# while RPM provides generate python3(gpoa.gpt.gpt) - mismatch requires skips.
# These cannot be reduced until gpoa/ becomes a proper Python package.

%add_python3_req_skip backend
%add_python3_req_skip backend.applier_backend
%add_python3_req_skip frontend.frontend_manager
%add_python3_req_skip gpt.dynamic_attributes
%add_python3_req_skip gpt.drives
%add_python3_req_skip gpt.envvars
%add_python3_req_skip gpt.files
%add_python3_req_skip gpt.filter
%add_python3_req_skip gpt.folders
%add_python3_req_skip gpt.gpo_dconf_mapping
%add_python3_req_skip gpt.gpt
%add_python3_req_skip gpt.inifiles
%add_python3_req_skip gpt.networkshares
%add_python3_req_skip gpt.polfile
%add_python3_req_skip gpt.printers
%add_python3_req_skip gpt.scriptsini
%add_python3_req_skip gpt.services
%add_python3_req_skip gpt.shortcuts
%add_python3_req_skip gpt.tasks
%add_python3_req_skip messages
%add_python3_req_skip plugin
%add_python3_req_skip storage
%add_python3_req_skip storage.fs_file_cache
%add_python3_req_skip storage.dconf_registry
%add_python3_req_skip util
%add_python3_req_skip util.arguments
%add_python3_req_skip util.config
%add_python3_req_skip util.dbus
%add_python3_req_skip util.exceptions
%add_python3_req_skip util.kerberos
%add_python3_req_skip util.logging
%add_python3_req_skip util.paths
%add_python3_req_skip util.preg
%add_python3_req_skip util.roles
%add_python3_req_skip util.rpm
%add_python3_req_skip util.samba_gpt
%add_python3_req_skip util.sid
%add_python3_req_skip util.signals
%add_python3_req_skip util.system
%add_python3_req_skip util.users
%add_python3_req_skip util.util
%add_python3_req_skip util.windows
%add_python3_req_skip util.xml
%add_python3_req_skip util.gpoa_ini_parsing
%add_python3_req_skip util.ipacreds
%add_python3_req_skip frontend.appliers.ini_file
%add_python3_req_skip util.gpp_lifecycle
%add_python3_req_skip storage.gpp_state
%add_python3_req_skip util.check_filters
%add_python3_req_skip util.secure_paths
%add_python3_req_skip util.windows_vars
%add_python3_req_skip frontend
%add_python3_req_skip frontend.applier_frontend
%add_python3_req_skip frontend.chromium_applier
%add_python3_req_skip frontend.cifs_applier
%add_python3_req_skip frontend.control_applier
%add_python3_req_skip frontend.cups_applier
%add_python3_req_skip frontend.envvar_applier
%add_python3_req_skip frontend.file_applier
%add_python3_req_skip frontend.firefox_applier
%add_python3_req_skip frontend.firewall_applier
%add_python3_req_skip frontend.folder_applier
%add_python3_req_skip frontend.gsettings_applier
%add_python3_req_skip frontend.ini_applier
%add_python3_req_skip frontend.kde_applier
%add_python3_req_skip frontend.laps_applier
%add_python3_req_skip frontend.networkshare_applier
%add_python3_req_skip frontend.ntp_applier
%add_python3_req_skip frontend.package_applier
%add_python3_req_skip frontend.polkit_applier
%add_python3_req_skip frontend.scripts_applier
%add_python3_req_skip frontend.shortcut_applier
%add_python3_req_skip frontend.systemd_applier
%add_python3_req_skip frontend.thunderbird_applier
%add_python3_req_skip frontend.yandex_browser_applier
%add_python3_req_skip frontend_plugins
%add_python3_req_skip frontend_plugins.dm_applier


Name: gpupdate
Version: 0.17.1
Release: alt1

Summary: GPT applier
License: GPLv3+
Group: Other
Url: https://github.com/altlinux/gpupdate
BuildArch: noarch

Requires: control

BuildRequires: rpm-build-python3
BuildRequires: gettext-tools
Requires: gpoa-lib = %version-%release
Requires: python3-module-rpm
Requires: python3-module-dbus
Requires: python3-module-configobj
Requires: python3-module-gssapi
Requires: python3-module-krb5
Requires: oddjob-%name >= 0.2.3
Requires: libnss-role >= 0.5.0
Requires: local-policy >= 0.4.9
Requires: pam-config >= 1.9.0
Requires: autofs
Requires: dconf-profile
Requires: packagekit
Requires: dconf
Requires: libgvdb-gir
Requires: freeipa-client-samba
# This is needed by shortcuts_applier
Requires: desktop-file-utils
# This is needed for smb file cache support
Requires: python3-module-smbc >= 1.0.23-alt3
# This is needed for laps
Requires: python3-module-libcng_dpapi
# These are needed by various appliers
Requires: python3-module-jinja2
Requires: python3-module-psutil
Requires: python3-module-dateutil

Source0: %name-%version.tar

%description
gpupdate is the facility to apply various GPO/GPT settings retrieved
from Active Directory domain in UNIX environment.

%package -n gpoa-lib
Summary: Shared library for GPOA - GPO Applier for Linux
Group: Development/Python
Requires: python3-module-dbus
Requires: python3-module-configobj
Requires: python3-module-samba
Requires: python3-module-rpm
Requires: python3-module-jinja2
Requires: python3-module-pygobject3
Requires: python3-module-sss_nss_idmap
Requires: python3-module-smbc >= 1.0.23-alt3
Requires: python3-module-libcng_dpapi
Requires: python3-module-defusedxml
Requires: python3-module-cryptography >= 42
Requires: ca-trust
Requires: libgvdb-gir
Requires: dconf
Requires: dbus-tools-gui
Requires: xdg-user-dirs

%description -n gpoa-lib
gpoa-lib is a shared library providing policy appliers, storage,
GPT parsing, plugin framework and utility modules for GPOA.
Can be used independently of gpupdate to apply Group Policy
settings in Linux environments.

%prep
%setup -q

%install
mkdir -p \
    %buildroot%python3_sitelibdir/
cp -r gpoa \
    %buildroot%python3_sitelibdir/
cp -r gpoa_lib/gpoa_lib \
    %buildroot%python3_sitelibdir/gpoa_lib

# Remove test directory and bytecode from gpoa-lib package
find %buildroot%python3_sitelibdir/gpoa_lib -name '__pycache__' -type d -exec rm -rf {} + 2>/dev/null || true
find %buildroot%python3_sitelibdir/gpoa_lib -name '*.pyc' -delete 2>/dev/null || true

# Generate translations
msgfmt \
    -o %buildroot%python3_sitelibdir/gpoa/locale/ru_RU/LC_MESSAGES/gpoa.mo \
    %buildroot%python3_sitelibdir/gpoa/locale/ru_RU/LC_MESSAGES/gpoa.po

# Generate plugin translations for gpoa_lib
for po_file in %buildroot%python3_sitelibdir/gpoa_lib/frontend_plugins/locale/*/LC_MESSAGES/*.po; do
    mo_file="${po_file%%.po}.mo"
    msgfmt -o "$mo_file" "$po_file"
done

mkdir -p \
    %buildroot%_bindir/ \
    %buildroot%_sbindir/ \
    %buildroot%_cachedir/%name/ \
    %buildroot%_cachedir/%{name}_file_cache/ \
    %buildroot%_cachedir/%name/creds

mkdir -p %buildroot%_prefix/libexec/%name
for entry in %_sbindir/gpoa %_sbindir/gpupdate-setup %_sbindir/gpupdate-machine-run \
             %_bindir/gpupdate %_prefix/libexec/%name/pkcon_runner \
             %_prefix/libexec/%name/scripts_runner; do
    script=%buildroot%python3_sitelibdir/gpoa/${entry##*/}
    chmod 0755 "$script"
    ln -sr "$script" "%buildroot$entry"
done

mkdir -p %buildroot%_datadir/%name
mv %buildroot%python3_sitelibdir/gpoa/templates \
    %buildroot%_datadir/%name/

mkdir -p %buildroot%_sysconfdir/%name
touch %buildroot%_sysconfdir/%name/environment

install -Dm0644 dist/%name.service %buildroot%_unitdir/%name.service
install -Dm0644 dist/%name.timer %buildroot%_unitdir/%name.timer
install -Dm0644 dist/%name-scripts-run.service %buildroot%_unitdir/%name-scripts-run.service
install -Dm0644 dist/%name-user.service %buildroot%{_user_unitdir}/%name-user.service
install -Dm0644 dist/%name-scripts-run-user.service %buildroot%{_user_unitdir}/%name-scripts-run-user.service
install -Dm0644 dist/%name-user.timer %buildroot%{_user_unitdir}/%name-user.timer
install -Dm0644 dist/system-policy-%name %buildroot%_sysconfdir/pam.d/system-policy-%name
install -Dm0644 dist/%name-remote-policy %buildroot%_sysconfdir/pam.d/%name-remote-policy
install -Dm0644 dist/%name.ini %buildroot%_sysconfdir/%name/%name.ini
install -Dm0644 dist/secure-paths.conf %buildroot%_sysconfdir/%name/secure-paths.conf
install -Dm0644 doc/gpoa.1 %buildroot/%_man1dir/gpoa.1
install -Dm0644 doc/gpupdate.1 %buildroot/%_man1dir/gpupdate.1
install -Dm0644 doc/gpupdate.service.1 \
    %buildroot/%_man1dir/gpupdate.service.1
install -Dm0644 doc/gpupdate-user.service.1 \
    %buildroot/%_man1dir/gpupdate-user.service.1
install -Dm0644 doc/gpupdate.ini.5 %buildroot/%_man5dir/gpupdate.ini.5
install -Dm0644 doc/secure-paths.conf.5 \
    %buildroot/%_man5dir/secure-paths.conf.5
install -Dm0644 completions/gpoa %buildroot/%_datadir/bash-completion/completions/gpoa
install -Dm0644 completions/gpupdate %buildroot/%_datadir/bash-completion/completions/gpupdate
install -Dm0644 completions/gpupdate-setup %buildroot/%_datadir/bash-completion/completions/gpupdate-setup

for i in gpupdate-localusers \
    gpupdate-group-users \
    gpupdate-system-uids \
    gpupdate-ssh
do
    install -pD -m755 "dist/$i" \
        "%buildroot%_sysconfdir/control.d/facilities/$i"
done

%preun
%preun_service gpupdate

%post
%post_service gpupdate
if [ -x "/bin/systemctl" ]; then
    PYTHONDONTWRITEBYTECODE=1 gpupdate-setup update
fi

# Remove storage in case we've lost compatibility between versions.
# The storage will be regenerated on GPOA start.
%define active_policy %_sysconfdir/local-policy/active
%triggerpostun -- %name < 0.9.13.6
rm -f %_cachedir/%name/registry.sqlite
if test -L %active_policy; then
    sed -i "s|^\s*local-policy\s*=.*|local-policy = $(readlink -f %active_policy)|" \
        %_sysconfdir/%name/%name.ini
fi

%files
%_sbindir/gpoa
%_sbindir/gpupdate-machine-run
%_sbindir/gpupdate-setup
%_bindir/gpupdate
%dir %_prefix/libexec/%name
%_prefix/libexec/%name/scripts_runner
%_prefix/libexec/%name/pkcon_runner
%python3_sitelibdir/gpoa
%_unitdir/%name.service
%_unitdir/%name-scripts-run.service
%_unitdir/%name.timer
%_man1dir/gpoa.1.*
%_man1dir/gpupdate.1.*
%_man1dir/gpupdate.service.1.*
%_man1dir/gpupdate-user.service.1.*
%_man5dir/gpupdate.ini.5.*
%_man5dir/secure-paths.conf.5.*
%_datadir/bash-completion/completions/gpoa
%_datadir/bash-completion/completions/gpupdate
%_datadir/bash-completion/completions/gpupdate-setup
%_user_unitdir/%name-user.service
%_user_unitdir/%name-user.timer
%_user_unitdir/%name-scripts-run-user.service
%dir %_sysconfdir/%name
%_sysconfdir/control.d/facilities/*
%config(noreplace) %_sysconfdir/%name/environment
%config(noreplace) %_sysconfdir/%name/%name.ini
%config(noreplace) %attr(0644,root,root) %_sysconfdir/%name/secure-paths.conf
%config(noreplace) %_sysconfdir/pam.d/system-policy-%name
%config(noreplace) %_sysconfdir/pam.d/%name-remote-policy
%dir %attr(0700, root, root) %_cachedir/%name
%dir %attr(0755, root, root) %_cachedir/%{name}_file_cache
%dir %attr(0700, root, root) %_cachedir/%name/creds
%exclude %python3_sitelibdir/gpoa/.pylintrc
%exclude %python3_sitelibdir/gpoa/.prospector.yaml
%exclude %python3_sitelibdir/gpoa/Makefile
%exclude %python3_sitelibdir/gpoa/test

%files -n gpoa-lib
%python3_sitelibdir/gpoa_lib
%_datadir/%name
%exclude %python3_sitelibdir/gpoa_lib/test
%doc API_REFERENCE.md API_REFERENCE_RU.md
%doc README.md PLUGIN_DEVELOPMENT_GUIDE.md PLUGIN_DEVELOPMENT_GUIDE_RU.md EXAMPLES.md
%doc doc

%changelog
* Mon Dec 28 2026 Valery Sinelnikov <greh@altlinux.org> 0.17.1-alt1
- Isolate failed GPOs in Samba and FreeIPA and preserve healthy updates.
- Warn on LDAP and GPT.INI version mismatches instead of aborting.
- Fix loopback processing and independent Machine and User policy updates.
- Fix compatibility with cached policies and user profiles from 0.16.4.
- Fix KDE, INI, Files, Folders, Scripts and Polkit policy processing.
- Improve error reporting and recovery from domain controller failures.

* Mon Dec 21 2026 Valery Sinelnikov <greh@altlinux.org> 0.17.0-alt1
- Speed up registry lookups, dconf reads and standalone SDK startup.
- Batch User GSettings reads and speed up original state restoration.
- Avoid rewriting unchanged browser policies, Polkit rules and dconf files.
- Skip unused computer GPTs and reuse verified Samba and FreeIPA snapshots.
- Scan GPT caches every 10 refreshes or 24 hours; prune after two scans.
- Bound file copy memory and preserve cached files on SMB transfer errors.
- Fix applyOnce tracking, environment cleanup and repeated INI updates.
- Honor boolean policy switches and avoid redundant systemd reloads.
- Enforce helper timeouts and report independent policy failures together.
- Require dbus-tools-gui and xdg-user-dirs for User policy processing.

* Tue Dec 15 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.7-alt1
- Fix User GPO permissions and loopback order across trusted domains.
- Fix Samba usershares and User CIFS drive mappings.
- Fix desktop shortcuts and restore User KDE settings on policy removal.
- Fix GSettings schema compilation and browser policy value types.
- Fix INI quoting, Polkit rules and User plugin filtering.
- Respect LAPS password history limits and report policy application failures.
- Fix standalone SDK imports, wheel packaging and concurrent dconf writes.

* Fri Dec 11 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.6-alt1
- Preserve unrelated Machine KDE settings and restore withdrawn assignments.
- Retain localized registry keys across dconf compilation and profile reads.
- Fix first-login user directory ownership and expand DesktopDir only on demand.

* Mon Dec 07 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.5-alt1
- Use effective dconf profiles by default and add policy-only registry inputs.
- Restore original Control, GSettings and browser settings on policy withdrawal.
- Add configurable sensitive-path protection with fixed permission profiles.
- Protect cron Files deployment and warn about ignored job names (W64).
- Keep cron tables nonexecutable and prevent unsafe Create activation.
- Report blocked file preferences on secure-path configuration errors (E98).
- Install configuration and service manuals in their man sections.
- Filter GPOs by ALT branch and reject incomplete policy updates.
- Integrate APT repositories with the Source plugin and block package
  installation until prerequisites are ready.
- Add opt-in machine certificate trust for ALT and Windows Root policies.
- Add preferred Samba controllers, failover and qualified user-name support.
- Validate FreeIPA Policy Master readiness and SYSVOL snapshot versions.
- Fix Windows LAPS routing in profile and policy modes.

* Thu Nov 12 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.4.1-alt1
- Added standalone execution APIs for registered plugins and NTP policies.
- Added opt-in plugin compliance checks with structured reports and a
  file-metadata reference checker.
- Added Python handler discovery, mixed-key batches and Control readback.
- Added explicit dconf paths and opt-in profile inputs for gpoa and SDK.
- Added optional per-handler SDK progress callbacks.
- Fixed typed dconf inputs and user-context validation in standalone APIs.
- Fixed CUPS preference actions and printer connection settings.
- Fixed local path checks, computer-name expansion and handling of
  unsupported preference families during merging.
- Fixed StorageWriter chaining, types, UID suffixes and compile errors.
- Fixed Polkit state isolation and on-demand local SID lookup.
- Fixed FreeIPA setup diagnostics and credential-cache isolation.
- Hardened application result validation and status/Control process cleanup.
- Updated API references, plugin development guides and examples.

* Thu Oct 15 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.4-alt1
- Added:
  gpupdate-machine-run for commands with isolated machine Kerberos credentials
  (closes: 60548)
  GPO-configurable user policy refresh on SSH login (closes: 53161)
  Chromium 153 integer-valued policy exceptions
  Optional strict exit status for policy scripts
- Fixed:
  User file policies creating root-owned home directories (closes: 48946)
  KDE policy application without a graphical environment (closes: 60718)
  Missing icon and comment in merged machine shortcuts (closes: 60563)
  GNOME and XFCE shortcut trust metadata (closes: 56019)
  Absolute local script paths (closes: 47135)
  Structured Chromium and Yandex JSON preservation through dconf
  (closes: 46281)
  Yandex numeric policy types for delays, limits and import settings
  ADMX numeric-value extraction for decimal elements and enums
  Packaged display manager plugin discovery and safe GDM background updates
  LightDM greeter detection and native INI configuration
  User polkit rule isolation, plugin execution and privilege-worker IPC
  GPO cache identity, FreeIPA refresh handling and loopback precedence
  Policy-scoped and per-user apply-once state, managed-file and hidden cleanup
  Cached policy application
  File-operation safety, bounded worker IPC and command-group cleanup
  Kerberos credential isolation and LAPS retry post-actions
  Native DWORD handling in Firewall and NTP, standalone GSettings lock updates
  Script preparation failures and active timer shutdown when disabling gpupdate
  Browser policy publication and GDM restoration across theme upgrades
  Configuration preservation on upgrade and policy execution error reporting
- Packaging:
  Ship shared applier templates with gpoa-lib
- Documentation:
  Clarified plugin translation paths and documented regression test scenarios

* Tue Sep 08 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.3-alt1
- Fixed:
  gpupdate.service: order after oddjobd.service at boot (closes: #56687)
- Both appliers aggregate via action->verdict dict instead of
  appending to per-verdict lists: one action = one verdict, the
  entry merged last wins (matches GPO merge order)
- polkit_applier_user reads machine-scoped polkit actions from the
  machine dconf database and excludes them from user-scoped rule
  files: machine policy takes precedence over user policy
- Machine-defined Deny_All suppresses the user-scoped Deny_All file
- Unknown verdict values are skipped instead of raising KeyError
- New debug code D334 for machine DB read failure (fallback: no
  exclusion, user rules unaffected)

* Mon Aug 10 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.2-alt1
- Added:
  ApplierResult status system with per-item success/failure/skip tracking (I37-I40)
  Per-applier and per-phase performance profiling (I41-I43, D331-D333)
  dconf key validation - skip invalid keys/sections with warning (W58/W59)
  dconf numeric segment encoding for path compatibility (AlexandorXiao)
- Changed:
  systemd_applier: shared D-Bus, single Reload()
  gsettings_applier: skip glib-compile-schemas when override unchanged
  Plugin manager: summary only when results available
- Fixed:
  LAPS: Get-LapsADPassword t field - hex FILETIME
  LAPS: msLAPS-EncryptedPasswordHistory on password rotation
  dconf_registry: return [] instead of None on empty keys
  freeipa_backend: apply local policy without domain GPOs
  gpupdate-setup: proper inifile object on freeipa enable
  kde_applier: Plasma/Update read from global registry
  kde_applier: D-Bus reload on target user session bus
  kde_applier: kinfo with HOME preserved + lazy version detection

* Thu Jul 23 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.1-alt1
- Fixed:
  Pkcon_runner: fix import error via realpath and package-qualified imports
  SecurePermissionsDisabled: fix key path slashes
  GPP cleanup: fix registry_factory returning instance instead of class
  GPP cleanup: fix cleanup_file path construction for individual files

* Tue Jun 23 2026 Valery Sinelnikov <greh@altlinux.org> 0.16.0-alt1
- Added:
  gpoa-lib subpackage with public API (StorageAdapter, StorageWriter, ApplierRunner)
  Targeting filters: IP range, MAC range, RAM, disk, battery, CPU, language, file
  FilterDomain support for both NetBIOS and FQDN domain names
- Changed:
  Split package into gpupdate + gpoa-lib
  INI file handling: protect comment markers, preserve double quotes
  Force rewrite INI values when formatting flags change

* Wed Apr 15 2026 Valery Sinelnikov <greh@altlinux.org> 0.15.0-alt1
- Added:
  GPP lifecycle management (applyOnce, removePolicy, disabled)
  Targeting filters for GPP preferences (computer, domain, user, group, date)
  Secure permissions and ownership for sensitive paths
  INI file special characters policy support
  INI file edit without section support
  Skip writing INI values that already match target
- Changed:
  Optimized Windows variable expansion (closes:55948)
  Refactored filter checking with caching and thread safety
- Fixed:
  Persist applyOnce flag to dconf so it works across GPOA runs
  Fix systemd unit enabling after unmask (closes:56049, 55954)
  Fix user-dirs.dirs for non-C locales (closes:54590)
  Fix gpupdate-setup help text typo (closes:56674)

* Thu Feb 26 2026 Danila Skachedubov <skachedubov@altlinux.org> 0.14.2-alt1
- Fix username resolution for trusted domain users

* Mon Feb 02 2026 Valery Sinelnikov <greh@altlinux.org> 0.14.1-alt1
- Fixed:
  get_dconf_dict call without username argument
  Editing the cache size in the Yandex browser has returned

* Thu Nov 27 2025 Valery Sinelnikov <greh@altlinux.org> 0.14.0-alt1
- Added:
  Comprehensive plugin development documentation in English and Russian
  GDM backup and restore functionality
  FreeIPA backend configuration and authentication
  libcng-dpapi dependency for LAPS support
  systemd-logind dependency to gpupdate service
  DMApplier plugin for display manager configuration
- Changed:
  Refactored plugin system infrastructure
  Optimized FreeIPA backend and configuration
- Fixed:
  GPO downloading and error handling
  Firewall reset command path safety check
  LAPS applier encryption mechanism
  Drive letters from GPO application instead of labels
  GPO processing with trusted domain support
  Shortcuts created via GPO are now marked as trusted (closes:56019)

* Mon Aug 25 2025 Valery Sinelnikov <greh@altlinux.org> 0.13.4-alt1
- Added:
  Production-ready modules: CUPS, file management, INI config (default),
  package management, script modules
  Fallback SID lookup for trusted domain users
  Missing log translations (laps: timezone, login)
  Added ownership handling for files within user home directory
- Changed:
  Refactored to use literals ({}, []) instead of constructors
  Final optimization passes and minor cleanups
  Updated copyright year
  Adjusted login time search and messages
- Fixed:
  Skipped policy retrieval for trusted users to avoid GPO errors
  Corrected login time tracking in laps
  Fixed typos
  Prevented subprocess errors from printing to console
  Adjusted call order (save_dconf - start_frontend)
- Removed:
  Legacy sid variable propagation and related helpers

* Sat Jul 26 2025 Evgeny Sinelnikov <sin@altlinux.org> 0.13.3-alt1
- Fixed machine account credentials initialization (closes: 55324)

* Thu Apr 03 2025 Valery Sinelnikov <greh@altlinux.org> 0.13.2-alt1
- Fixed: Check directory existence before cleanup to avoid errors(closes:53703)

* Fri Mar 14 2025 Valery Sinelnikov <greh@altlinux.org> 0.13.1-alt1
- Refined registry key handling: LAPS enablement and user presence check

* Thu Mar 06 2025 Valery Sinelnikov <greh@altlinux.org> 0.13.0-alt1
- Implemented Local Administrator Password Solution (LAPS) functionality,
  including support for Group Policy Object (GPO) keys to
  configure LAPS settings
- Added support for disabling cifsacl in autofs mounts (closes:52333)
- Implemented the ability to merge computer and user GPO shortcuts
- Added access restrictions to network directories of other users
- Added cleaning functionality for the autofs configuration catalog
- Added ability to configure KDE 6 files

* Tue Jan 14 2025 Valery Sinelnikov <greh@altlinux.org> 0.12.2-alt1
- Fixed interpretation of boolean values (closes:52683)

* Fri Jan 10 2025 Valery Sinelnikov <greh@altlinux.org> 0.12.1-alt1
- Fixed checking the path for existence (closes:52597)

* Tue Dec 10 2024 Valery Sinelnikov <greh@altlinux.org> 0.12.0-alt1
- Special thanks to Andrey Belgorodtsev (andrey@net55.su)
  for valuable pre-release testing and feedback
- Added applier thunderbird
- Added environment file cleaning (closes: 51016)
- Added the ability to set the name of the directory to automount
- Added the ability to remove the prefix from a sylink
  to the catalog in automount
- Added the ability to set the timeout in automount
- Added messages using the force mode
- Improved KDE update logic
- Added preservation of previous keys

* Fri Oct 11 2024 Valery Sinelnikov <greh@altlinux.org> 0.11.4-alt1
- Added skip plugin (closes: 51631)
- Fixed getting the network path (closes:51606)
- The _appliers sequence has been changed,
  package_applier has been moved to the end

* Fri Sep 06 2024 Valery Sinelnikov <greh@altlinux.org> 0.11.3-alt1
- Optimized string cleaning using str.translate()

* Wed Sep 04 2024 Valery Sinelnikov <greh@altlinux.org> 0.11.2-alt1
- Fixed data type handling in kde_applier
- Removing legacy unused code
- Added saving policy data without polfile
- Added escaping of special characters in data (closes: 51201)

* Tue Aug 27 2024 Valery Sinelnikov <greh@altlinux.org> 0.11.1-alt1
- Fixed setting links in shortcuts (closes: 51275)

* Fri Aug 09 2024 Valery Sinelnikov <greh@altlinux.org> 0.11.0-alt1
- Added saving preferences in dconf
- Added versioning support for gpt
- Added the ability to force gpt download
- Added completions for --force
- Added new exceptions for Chromium 126
- Added information to the man pages
- Fixed handling of incorrect valuename

* Mon Jul 08 2024 Valery Sinelnikov <greh@altlinux.org> 0.10.6-alt1
- Fixed firefox_applier errors

* Fri Jun 28 2024 Valery Sinelnikov <greh@altlinux.org> 0.10.5-alt1
- Correction of missing entries with a upper case
- Fixed string processing in date (closes: 50782)
- Fixed getting correct data for the user for pkcon_runner

* Thu Jun 27 2024 Valery Sinelnikov <greh@altlinux.org> 0.10.4-alt1
- Fixed the definition of the module activation check (closes: 50755)
- Fixed sorting of scripts (closes: 50756)
- Fixed reading key values from dconf
- Changed the method for getting the list of packages for pkcon_runner

* Wed Jun 19 2024 Valery Sinelnikov <greh@altlinux.org> 0.10.3-alt1
- Added autocompletion for gpoa, gpupdate, gpupdate-setup
- Added correct work with json data in keys for the Firefox browser
- Polkit_appliers changed to non-experimental
- Fixed bug of not clearing kde applier settings (closes: 50336)
- Fixed registry key reading (closes: 50553)
- Added waiting for data generation for scripts (closes: 50667)

* Fri Jun 07 2024 Valery Sinelnikov <greh@altlinux.org> 0.10.2-alt1
- Added some fixes to dconf_registry and scripts
- Fixed windows registry key reading for loopback

* Tue Jun 04 2024 Valery Sinelnikov <greh@altlinux.org> 0.10.1-alt1
- Added handling of unexpected data types when writing to dconf

* Mon May 13 2024 Valery Sinelnikov <greh@altlinux.org> 0.10.0-alt1
- A method for storing registry keys obtained from GPOs (Group Policy Objects)
  has undergone significant repairs. We have switched from using SQLite
  to using Dconf to improve data storage efficiency

* Wed Mar 13 2024 Valery Sinelnikov <greh@altlinux.org> 0.9.13.9-alt1
- Fixed premature removal of double slash

* Thu Feb 22 2024 Valery Sinelnikov <greh@altlinux.org> 0.9.13.8-alt1
- Added search for dc on the site
- Added compatibility support for the oldest versions of SQLAlchemy

* Mon Feb 05 2024 Valery Sinelnikov <greh@altlinux.org> 0.9.13.7-alt1
- Editing the cache size in the Yandex browser has returned (closes: 44621)
- Removed unnecessary calls to subprocess

* Wed Jan 31 2024 Valery Sinelnikov <greh@altlinux.org> 0.9.13.6-alt1
- Added support for hidden attribute for folders (closes: 48964)
- Added support for Cyrillic and spaces for mounting disks (closes: 49229)

* Fri Jan 12 2024 Valery Sinelnikov <greh@altlinux.org> 0.9.13.5-alt1
- Fixed blocking check for machine policies with multiple sections (closes: 48971)
- Extension of the valuename_typeint list for the admx-chromium 120.0
- Extension of the valuename_typeint list for the admx-yandex 118.0
- Changed PAM logic to prevent re-call (closes: 48973)
- Changed timer option OnStartupSec to prevent re-call

* Mon Dec 18 2023 Valery Sinelnikov <greh@altlinux.org> 0.9.13.4-alt1
- Fixed regular expression to search for wallpaper management section (closes: 48828)

* Wed Dec 13 2023 Valery Sinelnikov <greh@altlinux.org> 0.9.13.3-alt1
- Fixed bug handling of invalid username
  when requesting cache (closes: 48310)

* Tue Nov 28 2023 Valery Sinelnikov <greh@altlinux.org> 0.9.13.2-alt1
- Fixed kde_applier bug (closes: 47995)

* Wed Oct 18 2023 Valery Sinelnikov <greh@altlinux.org> 0.9.13.1-alt1
- Fixed kde_applier bug (closes: 47995)
- Fixed kde_applier bug (closes: 47996)
- Fixed kde_applier bug (closes: 47998)
- Fixed kde_applier bug (closes: 47820)
- Fixed shortcut_applier bug (closes: 47638)
- Fixed shortcut_applier bug (closes: 47641)
- Fixed systemd_applier bug (closes: 47652)

* Tue Sep 19 2023 Valery Sinelnikov <greh@altlinux.org> 0.9.13.0-alt1
- Added KDE applier
- Fixed loopback policy processing
- Fixed appliers exception for some chromium policies
- Fixed ntp error
- cifs_appliers, polkit_appliers changed to non-experimental

* Wed Jun 14 2023 Valery Sinelnikov <greh@altlinux.org> 0.9.12.6-alt1
- Added support for dictionaries as policy values for
  yandex_browser_applier and chromium_applier
- Extended functionality of ConfigObj to save comments ';'
- Added support for SQLAlchemy2 in storage
- Added 'cifsacl' option to mount templates

* Fri May 26 2023 Valery Sinelnikov <greh@altlinux.org> 0.9.12.5-alt1
- Fixed editing cache volume (DiskCacheSize) in Yandex browser (closes: 44621)
- The access to caching files has been fixed

* Sun Mar 19 2023 Evgeny Sinelnikov <sin@altlinux.org> 0.9.12.4-alt1
- Fixed an implementation of replace action in folder applier
- Improve file cache store() with copy in temporary file before saving
- Added implementation of using executable bit in file copy applier
- Fixed debug messages typos in file copy applier

* Tue Feb 28 2023 Evgeny Sinelnikov <sin@altlinux.org> 0.9.12.3-alt1
- Add support of set copyied files to be executed by paths and suffixes (extensions).
- Add support of saving comments in ini files.
- Add support samba-4.17 python interface for gp.gpclass instead of gpclass.

* Thu Dec 29 2022 Valery Sinelnikov <greh@altlinux.org> 0.9.12.2-alt2
- Fixed a typo in cifs_applier.py

* Thu Dec 29 2022 Evgeny Sinelnikov <sin@altlinux.org> 0.9.12.2-alt1
- Add support of create and delete symlinks in user home directory for mapped
  network drives in cifs applier
- Fix file copy applier support of delete files with substitution

* Tue Dec 13 2022 Evgeny Sinelnikov <sin@altlinux.org> 0.9.12.1-alt1
- Update file copy applier with substitution support
- Update translations for several logs

* Mon Dec 12 2022 Evgeny Sinelnikov <sin@altlinux.org> 0.9.12-alt2
- Update release with forgotten changes

* Sun Dec 11 2022 Evgeny Sinelnikov <sin@altlinux.org> 0.9.12-alt1
- Fixed mapped drive maps for user and add support for machine
 + Added label option support
 + Fixed letters collisions and assigning as Windows
- Replaced cifs applier mountpoints into shown gvfs directories:
 + /media/gpupdate/Drive - for system shares
 + /media/gpupdate/.Drive - for system hidden shares
 + /run/media/USERNAME/DriveUser - for user shares
 + /run/media/USERNAME/.DriveUser - for user hidden shares
- Added network shares support for user
- Fixed bug (closes: 44026) for chromium applier
- Added keylist handling when generating firefox settings (closes: 44209)
- Added a check of the need to scroll DC (scrolling DCs disabled by default!)
- Added the ability to generate rules for all polkit actions
- Added applier for Yandex.Browser

* Fri Sep 30 2022 Valery Sinelnikov <greh@altlinux.org> 0.9.11.2-alt1
- Fixed formation of the correct path for creating a user directory

* Tue Sep 27 2022 Valery Sinelnikov <greh@altlinux.org> 0.9.11.1-alt1
- Fixed merge for nodomain_backend
- Added support for complex types in chromium_applier

* Wed Sep 14 2022 Evgeny Sinelnikov <sin@altlinux.org> 0.9.11-alt1
- Add Chromium applier
- Update Firefox applier

* Fri Aug 26 2022 Valery Sinelnikov <greh@altlinux.org> 0.9.10-alt1
- INI-files preferences implementation
- Files preferences implementation
- Scripts (logon logoff startup shutdown) implementation
- UserPolicyMode set accordingly
- Folder bugs fixed
- Firefox app full release

* Thu Mar 03 2022 Valery Sinelnikov <greh@altlinux.org> 0.9.9.1-alt1
- Fixed method call (Closes: 41994)
- Removed unnecessary replace
- Fixed declaration of variable

* Fri Feb 18 2022 Evgeny Sinelnikov <sin@altlinux.org> 0.9.9-alt1
- Add gpupdate-remote-policy PAM substack (for pam_mount support)
- Added lookup for possible dc if first found is unreadable
- Correct folder applier (still experimental)
- Update logging and translations
- Fix error when control facilites not exists
- Add check for the presence of Gsettings schema and keys exists
- Add support of package applier via pkcon (still experimental)

* Mon Oct 25 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.8-alt1
- Added exception for org.gnome.Vino authentication-methods
- Fixed bug for alternative-port in org.gnome.Vino

* Wed Sep 29 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.7-alt1
- Fix regression with kestroy for user credential cache
- Update system-policy-gpupdate PAM-rules to ignore applying group policies
  for local users and system users with uid less than 500
- Add control facilities to rule system-policy-gpupdate rules:
  + gpupdate-group-users
  + gpupdate-localusers
  + gpupdate-system-uids

* Mon Sep 20 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.6-alt1
- Add support changed GPO List Processing for '**DelVals.' value name

* Tue Sep 14 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.5-alt1
- Refix local policy path detection
- gpupdate-setup: revert settings to default when disabled

* Tue Sep 14 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.4-alt1
- Add improvement with new local-policy system-policy control
- Fix gpupdate-setup and user service installation regressions
- Set empty local policy and local backend by default
- Fix local policy path detection

* Mon Sep 06 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.3-alt1
- Use NetBIOS name for Kerberos authentification
- Add support actions (create, update, delete, replace) for Shortcuts
- Add support GSettings with locks feature
- Add support file cache for special GSettings policy:
  Software\BaseALT\Policies\GSettings\org.mate.background.picture-filename
  (requires python smbc module with use_kerberos option support)

* Wed Jul 28 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.2-alt1
- Fix Shortcuts applier double running in user context
- Add LogonUser variable to expand_windows_var() function
- Add support of path variable expansion to Shortcuts applier

* Sun Jul 18 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.1-alt1
- Fix GSettings applier user part support
- Add support additional firefox appliers
- Add new windows policies mapping capability feature ruled by:
  Software\BaseALT\Policies\GPUpdate\WindowsPoliciesMapping
- Improve drop privileges mechanism with fork and dbus session

* Fri Jun 25 2021 Evgeny Sinelnikov <sin@altlinux.org> 0.9.0-alt1
- Change policies.json location for Firefox
- Set GSettings, Chromium and Firefox appliers
  not experimental and enabled by default

* Tue Dec 22 2020 Igor Chudov <nir@altlinux.org> 0.8.2-alt1
- Increased D-Bus timeouts on calls
- Minor logging fixes

* Wed Oct 07 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.8.1-alt3
- Fixed compatibility upgrade trigger condition

* Wed Oct 07 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.8.1-alt2
- Fixed compatibility upgrade trigger from 0.7 releases for update
  active local-policy in new gpupdate.ini configuartion file

* Fri Sep 11 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.8.1-alt1
- Workaround for control names with special symbols
- Improved logging on Kerberos errors

* Fri Sep 04 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.8.0-alt1
- Improve gpo applier logging
- Add new configuration file /etc/gpupdate/gpupdate.ini
- Fix folders applier regression
- kinit move to samba backend
- Replace gpupdate-setup utility with new implementation

* Wed Jul 01 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.7.0-alt1
- Add multiple appliers, part of which marks as experimental yet

* Wed May 20 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.6.0-alt2
- Update system-policy PAM-rules (clean system-auth-common, add pam_env support)
- Add dependency to pam-config later than 1.9.0 release

* Fri May 15 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.6.0-alt1
- Add drives policy for shared folders with cifs applier using autofs
- Update shortcuts policy with xdg-users-dir support for DESKTOP

* Wed Apr 22 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.5.0-alt1
- Update samba format: local.xml -> Machine/Registry.pol.xml
- Add support of ad-domain-controller local policy profile
- Set properly URL of project

* Mon Apr 20 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.4.5-alt1
- Add support for control system-policy and requires to new pam-config

* Sun Apr 19 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.4.4-alt1
- Add gpupdate-setup initialization script supported local-policy profiles

* Fri Mar 06 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.4.3-alt1
- Fix polfile merging
- Add support controls with strings values
- Initial SIGINT signal handling

* Wed Feb 19 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.4.2-alt1
- Change service type to 'simple' because gpoa is not systemd-aware
- Shortcuts fixes and improvements

* Wed Feb 12 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.4.1-alt1
- Update license to GPLv3+
- Run gpudate as root without user argument for Computer target only
- Fix chromium applier

* Thu Jan 30 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.4.0-alt1
- Update release with first pack of stabilization fixes

* Thu Jan 16 2020 Evgeny Sinelnikov <sin@altlinux.org> 0.3.0-alt1
- Add user appliers support and machine gsettings apllier
- Add require to oddjob-gpupdate

* Fri Dec 20 2019 Evgeny Sinelnikov <sin@altlinux.org> 0.2.1-alt2
- Add support system-policy for PAM settings

* Thu Dec 19 2019 Evgeny Sinelnikov <sin@altlinux.org> 0.2.1-alt1
- Next part of refactoring
- Add simple support adp

* Fri Dec 06 2019 Igor Chudov <nir@altlinux.org> 0.2.0-alt1
- Code refactored to work with storage facility
- Retrieval of HKCU preferences implemented
- Numerous backend and frontend stability improvements
- Chromium and Firefox appliers implemented

* Thu Nov 28 2019 Evgeny Sinelnikov <sin@altlinux.org> 0.1.0-alt1
- Change license to GPLv2+
- Refactor and separate code to backend and frontend

* Sun Nov 17 2019 Evgeny Sinelnikov <sin@altlinux.org> 0.0.3-alt1
- Clean code, fix functionality (Initialize cache if missing, retrieve SIDs)
- Run GPO applier as /usr/sbin/gpoa

* Fri Nov 15 2019 Igor Chudov <nir@altlinux.org> 0.0.2-alt1
- Removed hreg dependency
- Introduced caches for SIDs and Registry.pol file paths
- gpupdate transformed into simple gpoa starter
- gpoa learned to work with username
- Introduced TDB manager in order to work with samba-regedit registry
- DC domain detection now uses native python-samba functions to query LDAP

* Thu Nov 14 2019 Igor Chudov <nir@altlinux.org> 0.0.1-alt1
- Initial release
