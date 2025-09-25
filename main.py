from ppci.api import c_to_ir, ir_to_assembly, get_arch, objcopy, ir_to_object
from ppci.binutils.linker import link
from ppci.cli.link import create_platform_executable
from ppci.api import cc
from ppci.binutils.objectfile import print_object


def main():
    with open("sample.c", "r") as f:

        march = get_arch("riscv")

        # Compile C to IR
        ir_module = c_to_ir(f, march)
        asm_text = ir_to_assembly([ir_module], march)
        print(asm_text, end="")

        obj = ir_to_object([ir_module], march)

        create_platform_executable(obj, "output.elf")

        linked = link([obj], layout="examples/riscv/sifive_u.mmap", entry="main")
        print_object(linked)


        objcopy(linked, "coderam", "bin", "output.bin")
        # objcopy(linked, image_name, "hex", "output.hex")


if __name__ == "__main__":
    main()
