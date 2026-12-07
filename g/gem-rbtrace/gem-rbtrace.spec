%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%define        gemname rbtrace

Name:          gem-rbtrace
Version:       0.5.5
Release:       alt1
Summary:       Like strace but for ruby code
License:       MIT
Group:         Development/Ruby
Url:           https://github.com/tmm1/rbtrace
Vcs:           https://github.com/tmm1/rbtrace.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
# the bundled MessagePack C 1.1.0 archive is removed from the sources
Patch:         gem-rbtrace-system-msgpack.patch
BuildRequires(pre): rpm-build-ruby
BuildRequires: libmsgpack-c-devel
%if_enabled check
BuildRequires: gem(ffi) >= 1.0.6
BuildRequires: gem(msgpack) >= 0.4.3
BuildRequires: gem(optimist) >= 3.0.0
%endif

%description
rbtrace shows you method calls happening inside another ruby process in real
time. The traced process loads this gem; its C extension sends the events
over a POSIX message queue.

%package -n rbtrace
Summary:       Like strace but for ruby code executable(s)
Group:         Development/Other
BuildArch:     noarch
Requires:      %name = %EVR

%description -n rbtrace
Like strace but for ruby code executable(s): attach to a ruby process that
loads the rbtrace gem and show its method calls.

%package doc
Summary:       Like strace but for ruby code documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
Like strace but for ruby code documentation files.

%prep
%setup
%patch -p1
# the gemspec packs every file of the tree, the packaging directory too
rm -rv .gear

%build
%ruby_build

%install
%ruby_install
# the gemspec lists `git ls-files`: without git every file of the tree is
# installed, the tests, the CI and the test server of the repository too
rm -rv %buildroot%ruby_gemlibdir/{test,test.sh,server.rb,.github,gem-rbtrace-system-msgpack.patch}

%check
# the extension and the tracer library load with the system MessagePack C
ruby -I%buildroot%ruby_gemextdir -Ilib -e 'require "rbtrace"; require "rbtrace/rbtracer"; abort "no tracer" unless defined?(RBTracer)'

%files
%doc README.md LICENSE CHANGELOG
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%files -n rbtrace
%doc README.md
%_bindir/rbtrace

%if_enabled doc
%files doc
%doc README.md
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.5-alt1
- initial build for ALT Sisyphus
