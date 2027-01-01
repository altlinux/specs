%define _unpackaged_files_terminate_build 1
%def_with check

Name: pangolin-cli
Version: 0.25.0
Release: alt1

Summary: Pangolin CLI and client for Linux
License: AGPL-3.0
Group: Networking/Other
VCS: https://github.com/fosrl/cli
Url: https://docs.pangolin.net

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: pangolin@.service
Source3: pangolin-site.env
Patch0: %name-%version-alt.patch

ExclusiveArch: %go_arches
BuildRequires(pre): rpm-build-golang
BuildRequires: golang >= 1.26.0

%description
This is the official Pangolin CLI tool.

Since there isn't an official GUI application for Linux, this CLI serves as the
official Pangolin client for Linux devices.

%prep
%setup -a1
%patch0 -p1

%build
export LDFLAGS="-X github.com/fosrl/cli/internal/version.Version=%version \
                -X github.com/fosrl/cli/internal/config.ManagedBy=rpm"
%gobuild -o ./pangolin

%install
install -vDm 755 ./pangolin \
        %buildroot/%_bindir/pangolin
install -vDm 644 %SOURCE2 %buildroot%_unitdir/pangolin@.service
install -vDm 600 %SOURCE3 %buildroot%_sysconfdir/pangolin/site.env

mkdir -p %buildroot%_datadir/{bash-completion/completions,fish/vendor_completions.d,zsh/site-functions}
# Consume the first-run notice before capturing completion scripts.
export HOME="$PWD/.completion-home"
mkdir -p "$HOME"
./pangolin completion bash > /dev/null
./pangolin completion bash > %buildroot%_datadir/bash-completion/completions/pangolin
./pangolin completion fish > %buildroot%_datadir/fish/vendor_completions.d/pangolin.fish
./pangolin completion zsh > %buildroot%_datadir/zsh/site-functions/_pangolin

%check
%gotest ./...

%post
if sd_booted; then
    SYSTEMCTL=systemctl
    "$SYSTEMCTL" daemon-reload ||:
    if [ $1 -gt 1 ]; then
        "$SYSTEMCTL" try-restart 'pangolin@*.service' ||:
    fi
fi

%preun
if [ $1 -eq 0 ] && sd_booted; then
    SYSTEMCTL=systemctl
    "$SYSTEMCTL" --no-reload -q disable pangolin@.service ||:
    "$SYSTEMCTL" stop 'pangolin@*.service' ||:
fi

%files
%doc LICENSE README.md
%_bindir/pangolin
%_datadir/bash-completion/completions/pangolin
%_datadir/fish/vendor_completions.d/pangolin.fish
%_datadir/zsh/site-functions/_pangolin
%_unitdir/pangolin@.service
%dir %attr(0700,root,root) %_sysconfdir/pangolin
%config(noreplace) %attr(0600,root,root) %_sysconfdir/pangolin/site.env

%changelog
* Fri Jan 01 2027 Egor Ignatov <egori@altlinux.org> 0.25.0-alt1
- Update to 0.25.0.
- Add a systemd service template for Pangolin sites.
