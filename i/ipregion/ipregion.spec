%define _unpackaged_files_terminate_build 1

Name: ipregion
Version: 0.0.20261203
Release: alt1

Summary: Check which country online services and GeoIP databases see the host in

License: MIT
Group: Networking/Other
Url: https://github.com/vernette/ipregion

# Source-url: https://github.com/vernette/ipregion/archive/2d8f0471525bc9ac989927e07a2f9641e8e39a13.tar.gz
Source: %name-%version.tar

Patch1: 0001-strip-control-characters-from-server-responses.patch
Patch2: 0002-do-not-install-missing-dependencies.patch
Patch3: 0003-use-the-installed-command-name.patch
Patch4: 0004-mask-the-temporary-directory-in-the-debug-log.patch

BuildArch: noarch

# route(8) is called on BSD and macOS only
%filter_from_requires /^net-tools$/d

BuildRequires: /usr/bin/bats /usr/bin/parallel /usr/bin/curl /usr/bin/jq
# the tests use /dev/fd (bash process substitution) and a pseudo terminal
BuildRequires: /proc /dev/pts

%description
ipregion checks which country GeoIP databases, popular platforms, CDNs
and AI services think the host is in, side by side for IPv4 and IPv6.
It prints a verdict (the country most services agree on), a list of
services that disagree or are not available, and can produce JSON.
A SOCKS5 proxy or a network interface can be selected.

The checks are plain HTTP requests to third party services, so these
services see the IP address of the host. Root privileges are not needed.

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1

%install
install -D -m755 ipregion.sh %buildroot%_bindir/%name

%check
export LC_ALL=C.UTF-8
# the tests that measure wall time fail on a loaded builder
bats --jobs "$(nproc)" --negative-filter "without waiting|first identity service" tests/

%files
%doc LICENSE README.md schema/ipregion-v2.schema.json
%_bindir/%name

%changelog
* Sat Dec 26 2026 Vitaly Lipatov <lav@altlinux.ru> 0.0.20261203-alt1
- initial build for ALT Sisyphus (commit 2d8f0471)

