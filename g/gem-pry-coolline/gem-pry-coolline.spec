%define        _unpackaged_files_terminate_build 1
%define        gemname pry-coolline

Name:          gem-pry-coolline
Version:       0.2.6
Release:       alt1
Summary:       Live syntax-highlighting for the Pry REPL
License:       MIT
Group:         Development/Ruby
Url:           https://github.com/pry/pry-coolline
Vcs:           https://github.com/pry/pry-coolline.git
Packager:      Baltix Maintaining Team <baltix@packages.altlinux.org>
BuildArch:     noarch

Source:        %name-%version.tar

BuildRequires(pre): rpm-build-baltix
%baltix_with_parts doc,devel,check
BuildRequires: gem(pry) >= 0.13
%{?_enable_doc:BuildRequires: gem(rdoc)}
%if_enabled check
BuildRequires: gem(coolline) >= 0.5
BuildRequires: gem(rake) >= 13.0
BuildRequires: gem(riot) >= 0
%endif

%add_findreq_skiplist %ruby_gemslibdir/**/*
%add_findprov_skiplist %ruby_gemslibdir/**/*
%baltix_gem_use_dependency rake >= 13.0
%baltix_gem_use_dependency coolline >= 0.5
%baltix_gem_use_dependency pry >= 0.13
Requires:      ruby >= 2.0
Requires:      gem(coolline) >= 0.5
Requires:      gem(pry) >= 0.13
Provides:      gem(pry-coolline) = 0.2.6

%description
Live syntax-highlighting for the Pry REPL. The pry-coolline plugin provides live
syntax highlighting for the Pry REPL for Ruby 1.9.2+ (MRI).

It makes use of the coolline gem and the io/console library.
* Install the gem: gem install pry-coolline
* See the source code


%if_enabled    doc
%package       -n gem-pry-coolline-doc
Version:       0.2.6
Release:       alt1
Summary:       Live syntax-highlighting for the Pry REPL documentation files
Summary(ru_RU.UTF-8): Файлы сведений для самоцвета pry-coolline
Group:         Development/Documentation
BuildArch:     noarch

Requires:      gem(pry-coolline) = 0.2.6

%description   -n gem-pry-coolline-doc
Live syntax-highlighting for the Pry REPL documentation files.

Live syntax-highlighting for the Pry REPL. The pry-coolline plugin provides live
syntax highlighting for the Pry REPL for Ruby 1.9.2+ (MRI).

It makes use of the coolline gem and the io/console library.
* Install the gem: gem install pry-coolline
* See the source code

%description   -n gem-pry-coolline-doc -l ru_RU.UTF-8
Файлы сведений для самоцвета pry-coolline.
%endif


%if_enabled    devel
%package       -n gem-pry-coolline-devel
Version:       0.2.6
Release:       alt1
Summary:       Live syntax-highlighting for the Pry REPL development package
Summary(ru_RU.UTF-8): Файлы для разработки самоцвета pry-coolline
Group:         Development/Ruby
BuildArch:     noarch

Requires:      gem(pry-coolline) = 0.2.6
Requires:      gem(coolline) >= 0.5
Requires:      gem(pry) >= 0.13
Requires:      gem(rake) >= 13.0
Requires:      gem(riot) >= 0

%description   -n gem-pry-coolline-devel
Live syntax-highlighting for the Pry REPL development package.

Live syntax-highlighting for the Pry REPL. The pry-coolline plugin provides live
syntax highlighting for the Pry REPL for Ruby 1.9.2+ (MRI).

It makes use of the coolline gem and the io/console library.
* Install the gem: gem install pry-coolline
* See the source code

%description   -n gem-pry-coolline-devel -l ru_RU.UTF-8
Файлы для разработки самоцвета pry-coolline.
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
%doc CHANGELOG LICENSE README.md
%ruby_gemspec
%ruby_gemlibdir

%if_enabled    doc
%files         -n gem-pry-coolline-doc
%doc CHANGELOG LICENSE README.md
%ruby_gemdocdir
%endif

%if_enabled    devel
%files         -n gem-pry-coolline-devel
%doc CHANGELOG LICENSE README.md
%endif


%changelog
* Fri Dec 18 2026 Pavel Skrylev <majioa@altlinux.org> 0.2.6-alt1
- ^ 0.2.5 -> 0.2.6
- > used Baltix Policy

* Wed Jul 14 2021 Pavel Skrylev <majioa@altlinux.org> 0.2.5-alt1
- + packaged gem with Ruby Policy 2.0
