%define        _unpackaged_files_terminate_build 1
%define        gemname fluentd

Name:          gem-fluentd
Version:       1.20.1
Release:       alt1
Summary:       Fluentd: Unified Logging Layer (project under CNCF)
License:       Apache-2.0
Group:         Development/Ruby
Url:           https://github.com/fluent/fluentd
Vcs:           https://github.com/fluent/fluentd.git
Packager:      Ruby Maintainers Team <ruby@packages.altlinux.org>
BuildArch:     noarch

Source:        %name-%version.tar

BuildRequires(pre): rpm-build-baltix
%baltix_with_parts doc,devel,exec,check
%{?_enable_doc:BuildRequires: gem(rdoc)}
%if_enabled check
BuildRequires: gem(async-http) >= 0.86
BuildRequires: gem(aws-sdk-core) >= 3.191
BuildRequires: gem(aws-sigv4) >= 1.8
BuildRequires: gem(base64) >= 0.2
BuildRequires: gem(benchmark) >= 0
BuildRequires: gem(bundler) >= 0
BuildRequires: gem(console) >= 1.30
BuildRequires: gem(cool.io) >= 1.4.5
BuildRequires: gem(csv) >= 3.2
BuildRequires: gem(drb) >= 2.2
BuildRequires: gem(flexmock) >= 2.0
BuildRequires: gem(http_parser.rb) >= 0.5.1
BuildRequires: gem(json) >= 2.21
BuildRequires: gem(logger) >= 1.6
BuildRequires: gem(msgpack) >= 1.3.1
BuildRequires: gem(net-http) >= 0.8
BuildRequires: gem(oj) >= 2.14
BuildRequires: gem(ostruct) >= 0.6
BuildRequires: gem(parallel_tests) >= 3.7.0
BuildRequires: gem(rake) >= 13.0
BuildRequires: gem(rexml) >= 3.2
BuildRequires: gem(rr) >= 3.0
BuildRequires: gem(serverengine) >= 2.3.2
BuildRequires: gem(sigdump) >= 0.2.5
BuildRequires: gem(simplecov) >= 0.7
BuildRequires: gem(strptime) >= 0.2.4
BuildRequires: gem(test-unit) >= 3.3
BuildRequires: gem(test-unit-rr) >= 1.0
BuildRequires: gem(timecop) >= 0.9.10
BuildRequires: gem(tzinfo) >= 1.0
BuildRequires: gem(tzinfo-data) >= 1.0
BuildRequires: gem(uri) >= 1.0
BuildRequires: gem(webrick) >= 1.4
BuildRequires: gem(zstd-ruby) >= 2.0.6
BuildConflicts: gem(parallel_tests) >= 4
BuildConflicts: gem(timecop) >= 1
BuildConflicts: gem(zstd-ruby) >= 3
%endif

%add_findreq_skiplist %ruby_gemslibdir/**/*
%add_findprov_skiplist %ruby_gemslibdir/**/*
%baltix_gem_use_dependency http_parser.rb >= 0.5.1
%baltix_gem_use_dependency parallel_tests >= 3.7.0,parallel_tests < 4
%baltix_gem_use_dependency sigdump >= 0.2.5
%baltix_gem_use_dependency timecop >= 0.9.10,timecop < 1
%baltix_gem_use_dependency zstd-ruby >= 2.0.6,zstd-ruby < 3
%baltix_gem_use_dependency rake >= 13.0
%baltix_gem_use_dependency flexmock >= 2.0
%baltix_gem_use_dependency simplecov >= 0.7
%baltix_gem_use_dependency rr >= 3.0
%baltix_gem_use_dependency test-unit >= 3.3
%baltix_gem_use_dependency test-unit-rr >= 1.0
%baltix_gem_use_dependency oj >= 2.14
%baltix_gem_use_dependency console >= 1.30
%baltix_gem_use_dependency aws-sigv4 >= 1.8
%baltix_gem_use_dependency aws-sdk-core >= 3.191
%baltix_gem_use_dependency rexml >= 3.2
%baltix_gem_use_dependency msgpack >= 1.3.1
%baltix_gem_use_dependency cool.io >= 1.4.5
%baltix_gem_use_dependency serverengine >= 2.3.2
%baltix_gem_use_dependency tzinfo >= 1.0
%baltix_gem_use_dependency tzinfo-data >= 1.0
%baltix_gem_use_dependency strptime >= 0.2.4
%baltix_gem_use_dependency webrick >= 1.4
%baltix_gem_use_dependency uri >= 1.0
%baltix_gem_use_dependency net-http >= 0.8
%baltix_gem_use_dependency async-http >= 0.86
%baltix_gem_use_dependency base64 >= 0.2
%baltix_gem_use_dependency csv >= 3.2
%baltix_gem_use_dependency drb >= 2.2
%baltix_gem_use_dependency logger >= 1.6
%baltix_gem_use_dependency ostruct >= 0.6
Requires:      ruby >= 3.3
Requires:      gem(async-http) >= 0.86
Requires:      gem(base64) >= 0.2
Requires:      gem(bundler) >= 0
Requires:      gem(cool.io) >= 1.4.5
Requires:      gem(csv) >= 3.2
Requires:      gem(drb) >= 2.2
Requires:      gem(http_parser.rb) >= 0.5.1
Requires:      gem(json) >= 2.21
Requires:      gem(logger) >= 1.6
Requires:      gem(msgpack) >= 1.3.1
Requires:      gem(net-http) >= 0.8
Requires:      gem(ostruct) >= 0.6
Requires:      gem(serverengine) >= 2.3.2
Requires:      gem(sigdump) >= 0.2.5
Requires:      gem(strptime) >= 0.2.4
Requires:      gem(tzinfo) >= 1.0
Requires:      gem(tzinfo-data) >= 1.0
Requires:      gem(uri) >= 1.0
Requires:      gem(webrick) >= 1.4
Requires:      gem(zstd-ruby) >= 2.0.6
Conflicts:     gem(zstd-ruby) >= 3
Obsoletes:     ruby-fluentd < %EVR
Provides:      ruby-fluentd = %EVR
Provides:      gem(fluentd) = 1.20.1

%description
Fluentd collects events from various data sources and writes them to files,
RDBMS, NoSQL, IaaS, SaaS, Hadoop and so on. Fluentd helps you unify your logging
infrastructure (Learn more about the Unified Logging Layer).


%if_enabled    exec
%package       -n fluent
Version:       1.20.1
Release:       alt1
Summary:       Fluentd: Unified Logging Layer (project under CNCF) executable(s)
Summary(ru_RU.UTF-8): Исполнямка для самоцвета fluentd
Group:         Other
BuildArch:     noarch

Requires:      gem(fluentd) = 1.20.1
Requires:      gem(console) >= 1.30

%description   -n fluent
Fluentd: Unified Logging Layer (project under CNCF) executable(s).

Fluentd collects events from various data sources and writes them to files,
RDBMS, NoSQL, IaaS, SaaS, Hadoop and so on. Fluentd helps you unify your logging
infrastructure (Learn more about the Unified Logging Layer).

%description   -n fluent -l ru_RU.UTF-8
Исполнямка для самоцвета fluentd.
%endif


%if_enabled    doc
%package       -n gem-fluentd-doc
Version:       1.20.1
Release:       alt1
Summary:       Fluentd: Unified Logging Layer (project under CNCF) documentation files
Summary(ru_RU.UTF-8): Файлы сведений для самоцвета fluentd
Group:         Development/Documentation
BuildArch:     noarch

Requires:      gem(fluentd) = 1.20.1

%description   -n gem-fluentd-doc
Fluentd: Unified Logging Layer (project under CNCF) documentation files.

Fluentd collects events from various data sources and writes them to files,
RDBMS, NoSQL, IaaS, SaaS, Hadoop and so on. Fluentd helps you unify your logging
infrastructure (Learn more about the Unified Logging Layer).

%description   -n gem-fluentd-doc -l ru_RU.UTF-8
Файлы сведений для самоцвета fluentd.
%endif


%if_enabled    devel
%package       -n gem-fluentd-devel
Version:       1.20.1
Release:       alt1
Summary:       Fluentd: Unified Logging Layer (project under CNCF) development package
Summary(ru_RU.UTF-8): Файлы для разработки самоцвета fluentd
Group:         Development/Ruby
BuildArch:     noarch

Requires:      gem(fluentd) = 1.20.1
Requires:      gem(async-http) >= 0.86
Requires:      gem(aws-sdk-core) >= 3.191
Requires:      gem(aws-sigv4) >= 1.8
Requires:      gem(base64) >= 0.2
Requires:      gem(benchmark) >= 0
Requires:      gem(bundler) >= 0
Requires:      gem(console) >= 1.30
Requires:      gem(cool.io) >= 1.4.5
Requires:      gem(csv) >= 3.2
Requires:      gem(drb) >= 2.2
Requires:      gem(flexmock) >= 2.0
Requires:      gem(http_parser.rb) >= 0.5.1
Requires:      gem(json) >= 2.21
Requires:      gem(logger) >= 1.6
Requires:      gem(msgpack) >= 1.3.1
Requires:      gem(net-http) >= 0.8
Requires:      gem(oj) >= 2.14
Requires:      gem(ostruct) >= 0.6
Requires:      gem(parallel_tests) >= 3.7.0
Requires:      gem(rake) >= 13.0
Requires:      gem(rexml) >= 3.2
Requires:      gem(rr) >= 3.0
Requires:      gem(serverengine) >= 2.3.2
Requires:      gem(sigdump) >= 0.2.5
Requires:      gem(simplecov) >= 0.7
Requires:      gem(strptime) >= 0.2.4
Requires:      gem(test-unit) >= 3.3
Requires:      gem(test-unit-rr) >= 1.0
Requires:      gem(timecop) >= 0.9.10
Requires:      gem(tzinfo) >= 1.0
Requires:      gem(tzinfo-data) >= 1.0
Requires:      gem(uri) >= 1.0
Requires:      gem(webrick) >= 1.4
Requires:      gem(zstd-ruby) >= 2.0.6
Conflicts:     gem(parallel_tests) >= 4
Conflicts:     gem(timecop) >= 1
Conflicts:     gem(zstd-ruby) >= 3

%description   -n gem-fluentd-devel
Fluentd: Unified Logging Layer (project under CNCF) development package.

Fluentd collects events from various data sources and writes them to files,
RDBMS, NoSQL, IaaS, SaaS, Hadoop and so on. Fluentd helps you unify your logging
infrastructure (Learn more about the Unified Logging Layer).

%description   -n gem-fluentd-devel -l ru_RU.UTF-8
Файлы для разработки самоцвета fluentd.
%endif


%prep
%setup

%build
%baltix_build

%install
%baltix_install

%check
%baltix_test

%files
%doc CHANGELOG.md CONTRIBUTING.md LICENSE README.md
%ruby_gemspec
%ruby_gemlibdir

%if_enabled    exec
%files         -n fluent
%doc CHANGELOG.md CONTRIBUTING.md LICENSE README.md
%_bindir/fluent-binlog-reader
%_bindir/fluent-ca-generate
%_bindir/fluent-cap-ctl
%_bindir/fluent-cat
%_bindir/fluent-ctl
%_bindir/fluent-debug
%_bindir/fluent-gem
%_bindir/fluent-plugin-config-format
%_bindir/fluent-plugin-generate
%_bindir/fluentd
%endif

%if_enabled    doc
%files         -n gem-fluentd-doc
%doc CHANGELOG.md CONTRIBUTING.md LICENSE README.md
%ruby_gemdocdir
%endif

%if_enabled    devel
%files         -n gem-fluentd-devel
%doc CHANGELOG.md CONTRIBUTING.md LICENSE README.md
%endif


%changelog
* Thu Dec 10 2026 Pavel Skrylev <majioa@altlinux.org> 1.20.1-alt1
- ^ 1.19.2 -> 1.20.1
- ! fixed of:
 + CVE-2026-44024
 + CVE-2026-44025
 + CVE-2026-44160
 + CVE-2026-44161
 + GHSA-5hq3-r276-rfr5
 + GHSA-g69w-f42r-xp35
 + GHSA-h3xv-5jpx-r4j2
 + GHSA-x455-r5cg-h9p9

* Wed Apr 15 2026 Pavel Skrylev <majioa@altlinux.org> 1.19.2-alt1.1
- ! fixed dep to gem timecop

* Fri Mar 20 2026 Pavel Skrylev <majioa@altlinux.org> 1.19.2-alt1
- ^ 1.18.0 -> 1.19.2

* Fri Feb 07 2025 Pavel Skrylev <majioa@altlinux.org> 1.18.0-alt1
- ^ 1.14.6 -> 1.18.0

* Wed Oct 19 2022 Pavel Skrylev <majioa@altlinux.org> 1.14.6-alt1.1
- !build gem build requires due to novel gems

* Tue Apr 19 2022 Pavel Skrylev <majioa@altlinux.org> 1.14.6-alt1
- ^ 1.14.0 -> 1.14.6

* Thu Sep 02 2021 Pavel Skrylev <majioa@altlinux.org> 1.14.0-alt1
- ^ 1.9.3 -> 1.14.0

* Mon Mar 30 2020 Mikhail Gordeev <obirvalger@altlinux.org> 1.9.3-alt2
- Change used ruby documentation macro

* Thu Mar 19 2020 Mikhail Gordeev <obirvalger@altlinux.org> 1.9.3-alt1
- new version 1.9.3

* Thu Sep 27 2018 Mikhail Gordeev <obirvalger@altlinux.org> 1.2.5-alt1
- Initial build for Sisyphus
