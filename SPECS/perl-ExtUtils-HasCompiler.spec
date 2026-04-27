Name:           perl-ExtUtils-HasCompiler
Version:        0.025
Release:        1%{?dist}
BuildArch:      noarch

Summary:        Check for the presence of a compiler (XS capability)
Summary(ru):    Проверка наличия компилятора для XS

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/ExtUtils-HasCompiler
Source0:        https://cpan.metacpan.org/authors/id/L/LE/LEONT/ExtUtils-HasCompiler-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

BuildRequires:  perl(base)
BuildRequires:  perl(Carp)
BuildRequires:  perl(Config)
BuildRequires:  perl(DynaLoader)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::Mksymlists)
BuildRequires:  perl(File::Basename)
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(File::Temp)

BuildRequires:  perl(blib)
BuildRequires:  perl(Cwd)
BuildRequires:  perl(File::Path)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(IO::Handle)
BuildRequires:  perl(IPC::Open3)
BuildRequires:  perl(Test::More)

Requires:       perl(DynaLoader)
Requires:       perl(ExtUtils::Mksymlists)

%description
ExtUtils::HasCompiler tries to determine whether the current host is capable of
compiling, linking, and loading XS modules (native Perl extensions). This is
useful for deciding whether XS code can be built or a pure-Perl fallback should
be used.

%description -l ru
ExtUtils::HasCompiler пытается определить, способен ли текущий хост компилировать,
линковать и загружать XS-модули (нативные расширения Perl). Это полезно, когда
пакет должен понять: можно ли собирать XS прямо сейчас или нужно использовать
pure-Perl fallback.

%prep
%autosetup -n ExtUtils-HasCompiler-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.025-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
