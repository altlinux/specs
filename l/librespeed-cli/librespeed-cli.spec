%global import_path github.com/librespeed/librespeed-cli
Name:    librespeed-cli
Version: 1.0.16
Release: alt1

Summary: Command line client for LibreSpeed
License: LGPL-3.0
Group:   Other
Url:     https://github.com/librespeed/speedtest-cli

Source: %name-%version.tar
Source1: vendor.tar
Source2: russian-servers.json

BuildRequires(pre): rpm-build-golang
BuildRequires: golang

Conflicts: speedtest-cli

%description
This is a command line interface for LibreSpeed speed test backends, written in
Go.

Useful server list is available at /usr/share/librespeed-cli:
/usr/bin/speedtest-cli --local-json /usr/share/librespeed-cli/russian-servers.json

%prep
%setup
tar xf %SOURCE1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

%golang_prepare
export LDFLAGS="-X github.com/librespeed/speedtest-cli/defs.ProgName=speedtest-cli \
                -X github.com/librespeed/speedtest-cli/defs.ProgVersion=%version \
                -X github.com/librespeed/speedtest-cli/defs.BuildDate=$(date -u +%%Y%%m%%d)"

cd .build/src/%import_path
%golang_build .

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install
install -Dpm0644 %SOURCE2 %buildroot%_datadir/%name/russian-servers.json

%files
%doc *.md
%_bindir/*
%_datadir/%name

%changelog
* Wed Dec 30 2026 Andrey Cherepanov <cas@altlinux.org> 1.0.16-alt1
- New version.

* Thu Dec 24 2026 Andrey Cherepanov <cas@altlinux.org> 1.0.15-alt1
- Initial build for Sisyphus.
