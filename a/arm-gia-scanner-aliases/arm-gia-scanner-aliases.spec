%define _unpackaged_files_terminate_build 1
%def_with check

Name: arm-gia-scanner-aliases
Version: 0.1.0
Release: alt1

Summary: Stable USB scanner names for GIA-11 workstations
License: GPL-3.0-or-later
Group: Graphics
BuildArch: noarch

Source: %name-%version.tar
Source1: %pyproject_deps_config_name

# python3-module-sane lacks the PyPI-name Provides: https://bugzilla.altlinux.org/61816
Requires: python3-module-sane
%add_pyproject_deps_runtime_filter '^python-sane$'
%pyproject_runtimedeps_metadata

BuildRequires(pre): rpm-build-pyproject
BuildRequires(pre): rpm-macros-systemd
%pyproject_builddeps_build

%if_with check
BuildRequires(pre): rpm-build-vm
BuildRequires(pre): rpm-build-vm-createimage
%add_pyproject_deps_check_filter '^python-sane$'
%pyproject_builddeps_metadata_extra test
%pyproject_builddeps_check
BuildRequires: /proc
BuildRequires: libsane-devel
BuildRequires: pkg-config
BuildRequires: python3-module-sane
BuildRequires: rsync
BuildRequires: sane
BuildRequires: udev
%endif

%description
Maintain stable SANE names for GIA-11 based on USB vendor, product and serial number.
Refresh the package section of the system dll.aliases file on USB events.

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install
install -pDm755 src/arm-gia-scanner-aliases %buildroot%_bindir/arm-gia-scanner-aliases
install -pDm644 src/arm-gia-scanner-aliases.path %buildroot%_unitdir/arm-gia-scanner-aliases.path
install -pDm644 src/arm-gia-scanner-aliases.service %buildroot%_unitdir/arm-gia-scanner-aliases.service
install -pDm644 src/90-arm-gia-scanner-aliases.rules %buildroot%_udevrulesdir/90-arm-gia-scanner-aliases.rules
install -pDm644 src/arm-gia-scanner-aliases.tmpfiles %buildroot%_tmpfilesdir/arm-gia-scanner-aliases.conf
mkdir -p %buildroot%_unitdir/multi-user.target.wants
ln -s ../arm-gia-scanner-aliases.path \
    %buildroot%_unitdir/multi-user.target.wants/arm-gia-scanner-aliases.path

%check
%pyproject_run_pytest -v tests
sane_version=$(pkg-config --modversion sane-backends)
sane_major=$(echo "$sane_version" | cut -d. -f1)
sane_libdir=$(pkg-config --variable=libdir sane-backends)
gcc %optflags -shared -fPIC $(pkg-config --cflags sane-backends) \
    -o libsane-stablefixture.so integration/fixture.c $(pkg-config --libs sane-backends)
timeout 300 vm-run --rootfs --rsync=%buildroot/ --sbin --udevd --maxcpu=2 --mem=512M \
    --append=arm_gia_check -device qemu-xhci \
    %__python3 integration/check_vm.py libsane-stablefixture.so \
    "$sane_libdir/sane/libsane-stablefixture.so.$sane_major"

%post
%post_systemd_postponed arm-gia-scanner-aliases.path
if sd_booted; then
    touch /run/arm-gia-scanner-aliases.pending
    systemctl start --no-block arm-gia-scanner-aliases.path || :
fi

%preun
if [ "$1" -eq 0 ]; then
    path_was_active=
    if sd_booted; then
        if systemctl is-active --quiet arm-gia-scanner-aliases.path; then
            path_was_active=1
        fi
        if ! systemctl stop arm-gia-scanner-aliases.path arm-gia-scanner-aliases.service; then
            if [ -n "$path_was_active" ]; then
                systemctl start --no-block arm-gia-scanner-aliases.path || :
            fi
            exit 1
        fi
    fi
    if [ -d %_sysconfdir/sane.d ] &&
       ! %_bindir/arm-gia-scanner-aliases --remove; then
        if [ -n "$path_was_active" ]; then
            touch /run/arm-gia-scanner-aliases.pending
            systemctl start --no-block arm-gia-scanner-aliases.path || :
        fi
        echo 'Restore a safe dll.aliases file before erasing arm-gia-scanner-aliases.' >&2
        exit 1
    fi
fi

%postun
if [ "$1" -eq 0 ] && sd_booted; then
    rm -f /run/arm-gia-scanner-aliases.pending
fi

%files
%doc LICENSE README.md
%_bindir/arm-gia-scanner-aliases
%python3_sitelibdir/arm_gia_scanner_aliases/
%python3_sitelibdir/%{pyproject_distinfo arm_gia_scanner_aliases}
%_unitdir/arm-gia-scanner-aliases.path
%_unitdir/arm-gia-scanner-aliases.service
%_unitdir/multi-user.target.wants/arm-gia-scanner-aliases.path
%_udevrulesdir/90-arm-gia-scanner-aliases.rules
%_tmpfilesdir/arm-gia-scanner-aliases.conf

%changelog
* Mon Dec 07 2026 Ajrat Makhmutov <rauty@altlinux.org> 0.1.0-alt1
- Initial release.
