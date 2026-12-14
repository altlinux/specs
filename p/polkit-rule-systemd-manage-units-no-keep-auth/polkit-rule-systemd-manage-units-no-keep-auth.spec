Name: polkit-rule-systemd-manage-units-no-keep-auth
Version: 0.1
Release: alt1
Summary: Polkit rule requiring password authentication for systemd manage-units
License: GPL-3.0-or-later
Group: Other
URL: https://altlinux.org/Polkit
BuildArch: noarch
Requires: polkit

%description
%summary.

%install
install -d %buildroot%_datadir/polkit-1/rules.d
cd %buildroot%_datadir/polkit-1/rules.d
cat > 50-org.freedesktop.systemd1.manage-units-no-keep-auth.rules << 'EOF' 
polkit.addRule(function(action, subject) {
    if (action.id == "org.freedesktop.systemd1.manage-units") {
        return polkit.Result.AUTH_ADMIN;
    }
});
EOF

%files
%_datadir/polkit-1/rules.d/50-org.freedesktop.systemd1.manage-units-no-keep-auth.rules

%changelog
* Mon Dec 14 2026 Anton Midyukov <antohami@altlinux.org> 0.1-alt1
- Initial build.
