# Unpackaged files in buildroot should terminate build
%define _unpackaged_files_terminate_build 1

Name: pam-ipmi
Version: 0.1
Release: alt1.gitee3d6e8.1

Summary: PAM modules for IPMI password management
License: Apache-2.0
Group: Other
URL: https://github.com/openbmc/pam-ipmi
VCS: https://github.com/openbmc/pam-ipmi.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: libpam0-devel
BuildRequires: libssl-devel

%description
PAM modules for OpenBMC that manage passwords of users in the IPMI group.
Provides pam_ipmicheck (validates username/password length limits required
by IPMI) and pam_ipmisave (stores clear-text passwords in encrypted form
for IPMI authentication), used together with pam_unix via pam_chauthtok().

# Initial stage. Prepare sources
%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%files
# ipmi_pass / key_file may change at runtime: use %config(noreplace)
# to avoid overwriting them on upgrade.
%config(noreplace) %attr(0600,root,root) %_sysconfdir/ipmi_pass
%config(noreplace) %attr(0600,root,root) %_sysconfdir/key_file

%_pam_modules_dir/pam_ipmicheck.so
%_pam_modules_dir/pam_ipmisave.so

%changelog
* Sat Nov 21 2026 Anatoly Mukosey <mukav@altlinux.org> 0.1-alt1.gitee3d6e8.1
- Initial build for Sisyphus.
