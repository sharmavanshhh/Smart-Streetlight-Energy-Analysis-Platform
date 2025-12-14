function Header() {
    return (
        <header className="bg-black border-b border-neutral-800">
            <div className="max-w-8xl mx-auto px-16 lg:px-32">
                <div className="flex items-center justify-between h-14">
                    <div className="flex items-center gap-3">
                        <div className="w-2 h-2 bg-red-500 rounded-full animate-pulse"></div>
                        <h1 className="text-base font-semibold text-white tracking-tight">
                            Smart Streetlight Energy Analysis Platform
                        </h1>
                    </div>
                    <span className="text-sm text-neutral-500 font-bold">
                        Made by: Vansh Sharma
                    </span>
                </div>
            </div>
        </header>
    );
}

export default Header;
