%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%define        gemname vmstat

Name:          gem-vmstat
Version:       2.3.1
Release:       alt1
Summary:       A focused and fast library to gather system information
License:       MIT
Group:         Development/Ruby
Url:           https://github.com/threez/ruby-vmstat
Vcs:           https://github.com/threez/ruby-vmstat.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
BuildRequires(pre): rpm-build-ruby
%if_enabled check
BuildRequires: gem(rspec)
BuildRequires: gem(timecop)
BuildRequires: gem(rspec-its)
BuildRequires: /proc
%endif

%description
A focused and fast library to gather memory, cpu, network, load average
and disk information.

%package doc
Summary:       A focused and fast library to gather system information documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
A focused and fast library to gather system information documentation files.

%prep
%setup
# the gemspec packs every file of the tree, the packaging directory too
rm -rv .gear

%build
%ruby_build

%install
%ruby_install
# internal headers of the extension (BSD/Mach code paths), nothing builds against them
rm -rv %buildroot%ruby_includedir/vmstat

%check
# hasher has only the loopback interface, no ethernet device
ruby -I%buildroot%ruby_gemextdir -Ilib -rrspec/core -rrspec/its -e '
RSpec.configure { |c| c.filter_run_excluding full_description: /should filter ethernet devices/ }
exit RSpec::Core::Runner.run(["spec"])'

%files
%doc README.md LICENSE.txt
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README.md
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.1-alt1
- initial build for ALT Sisyphus
