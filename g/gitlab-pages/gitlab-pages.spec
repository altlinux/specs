%global import_path gitlab.com/gitlab-org/gitlab-pages

Name:    gitlab-pages
Version: 18.0.6
Release: alt1

Summary: GitLab Pages daemon for serving static websites

License: MIT
Group:   Networking/Other
Url:     https://gitlab.com/gitlab-org/gitlab-pages

# Source-url: https://gitlab.com/gitlab-org/gitlab-pages/-/archive/v%version/gitlab-pages-v%version.tar.gz
Source:  %name-%version.tar
Source1: %name-development-%version.tar
Source2: %name.service
Source3: %name.conf
Source4: %name.sysusers
Source5: %name.tmpfiles

ExclusiveArch: x86_64

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.23.0

%description
GitLab Pages is a daemon used to serve static websites for
GitLab users. It can serve content from a project's public/
directory or from a custom root using GitLab's Pages feature.

%prep
%setup -a1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export GOFLAGS="-mod=vendor"
export GOPROXY=off
export GOTOOLCHAIN=local

%golang_prepare

cd .build/src/%import_path
# The optional Stackdriver profiler adds 25% to the stripped executable.
go build -ldflags "-X main.VERSION=%version -X main.REVISION=v%version" \
    -o gitlab-pages .

%install
cd .build/src/%import_path
install -Dpm755 gitlab-pages %buildroot%_bindir/gitlab-pages

install -Dpm644 %SOURCE2 %buildroot%_unitdir/%name.service
install -Dpm644 %SOURCE3 %buildroot%_sysconfdir/%name/gitlab-pages.conf
install -Dpm644 %SOURCE4 %buildroot%_sysusersdir/%name.conf
install -Dpm644 %SOURCE5 %buildroot%_tmpfilesdir/%name.conf

%pre
%sysusers_create_package %name %SOURCE4

%post
%tmpfiles_create %name.conf

%check
cd .build/src/%import_path
export GOPATH="$PWD/../../..:%go_path"
export GOFLAGS="-mod=vendor"
export GOPROXY=off
export GOTOOLCHAIN=local
./gitlab-pages -version | grep -F '%version'
go test ./internal/domain ./internal/serving/...

%files
%doc README.md LICENSE
%_bindir/gitlab-pages
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/gitlab-pages.conf
%_unitdir/%name.service
%_sysusersdir/%name.conf
%_tmpfilesdir/%name.conf

%changelog
* Fri Mar 13 2026 Vitaly Lipatov <lav@altlinux.ru> 18.0.6-alt1
- initial build for ALT Sisyphus

