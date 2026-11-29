%global import_path gitlab.com/gitlab-org/gitlab/workhorse

Name:    gitlab-workhorse
Version: 18.0.6
Release: alt1

Summary: Smart reverse proxy for GitLab

License: MIT
Group:   Networking/Other
Url:     https://gitlab.com/gitlab-org/gitlab-foss

# Source-url: https://gitlab.com/gitlab-org/gitlab-foss/-/archive/v%version/gitlab-foss-v%version.tar.gz
Source:  %name-%version.tar
Source1: %name-development-%version.tar
Source2: %name.service
Source3: %name.tmpfiles
Source4: %name.config.toml
Source5: secret_test.go
Source6: nginx_test.go
Source7: %name.sysusers

ExclusiveArch: x86_64

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.23

%description
GitLab Workhorse is a smart reverse proxy for GitLab. It handles
"large" HTTP requests such as file downloads, file uploads, Git
push/pull and Git archive downloads.

Workhorse itself is not a feature, but there are several features in
GitLab that would not work efficiently without Workhorse.

%prep
%setup -a1

%build
export GOFLAGS="-mod=vendor"
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
export GO_TAGS="tracer_static tracer_static_jaeger continuous_profiler_stackdriver"

mkdir -p bin
go build -trimpath -ldflags "-B gobuildid -X main.Version=v%version -X main.BuildTime=19700101.000000" \
    -tags "$GO_TAGS" -o bin/ ./cmd/...

%install
install -Dpm755 bin/gitlab-workhorse %buildroot%_bindir/gitlab-workhorse
install -Dpm755 bin/gitlab-resize-image %buildroot%_bindir/gitlab-resize-image
install -Dpm755 bin/gitlab-zip-cat %buildroot%_bindir/gitlab-zip-cat
install -Dpm755 bin/gitlab-zip-metadata %buildroot%_bindir/gitlab-zip-metadata

install -Dpm644 %SOURCE2 %buildroot%_unitdir/%name.service
install -Dpm644 %SOURCE3 %buildroot%_tmpfilesdir/%name.conf
install -Dpm644 %SOURCE4 %buildroot%_sysconfdir/%name/config.toml
install -Dpm644 %SOURCE7 %buildroot%_sysusersdir/%name.conf

%pre
%sysusers_create_package %name %SOURCE7

%post
%tmpfiles_create %name.conf

%check
export GOFLAGS="-mod=vendor"
export GOPROXY=off GOSUMDB=off GOTOOLCHAIN=local
bin/gitlab-workhorse -version | grep -F 'v%version'
# The production tar contains no tests; copy just these offline unit tests.
cp %SOURCE5 internal/secret/secret_test.go
cp %SOURCE6 internal/helper/nginx/nginx_test.go
go test -count=1 -timeout=60s ./internal/secret ./internal/helper/nginx

%files
%doc README.md LICENSE
%_bindir/gitlab-workhorse
%_bindir/gitlab-resize-image
%_bindir/gitlab-zip-cat
%_bindir/gitlab-zip-metadata
%_unitdir/%name.service
%_sysusersdir/%name.conf
%_tmpfilesdir/%name.conf
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/config.toml

%changelog
* Fri Mar 13 2026 Vitaly Lipatov <lav@altlinux.ru> 18.0.6-alt1
- initial build for ALT Sisyphus

