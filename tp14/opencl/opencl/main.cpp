// main.cpp
#include <CL/cl.h>
#include <iostream>

int main() {
    // Langkah 1: Mencari dan inisialisasi OpenCL platform
    cl_platform_id platform;
    clGetPlatformIDs(1, &platform, NULL);

    // Langkah 2: Discover and initialize the OpenCL devices Mencari dan inisialisasi perangkat OpenCL
    cl_device_id device;
    clGetDeviceIDs(platform, CL_DEVICE_TYPE_GPU, 1, &device, NULL);

    // Langkah 3:Membuat konteks OpenCL
    cl_context context = clCreateContext(NULL, 1, &device, NULL, NULL, NULL);

    // Langkah 4: Membuat perintah antrian dengan properties
    cl_command_queue queue = clCreateCommandQueueWithProperties(context, device, 0, NULL);

    // Langkah 5: Load dan compile kernel OpenCL
    const char* kernelSource = "__kernel void hello_world(__global char* message) {"
        "    const char msg[] = \"Hello World!\";"
        "    for (int i = 0; i < sizeof(msg); ++i) {"
        "        message[i] = msg[i];"
        "    }"
        "}";
    cl_program program = clCreateProgramWithSource(context, 1, &kernelSource, NULL, NULL);
    clBuildProgram(program, 1, &device, NULL, NULL, NULL);

    // Mengecek apakah kompilasi kernel ada yang error
    cl_build_status buildStatus;
    clGetProgramBuildInfo(program, device, CL_PROGRAM_BUILD_STATUS, sizeof(cl_build_status), &buildStatus, NULL);
    if (buildStatus != CL_SUCCESS) {
        std::cerr << "Error compiling the OpenCL kernel." << std::endl;
        return 1;
    }

    // Langkah 6: Membuat kernel OpenCL 
    cl_kernel kernel = clCreateKernel(program, "hello_world", NULL);

    // Langkah 7: Membuat buffer untuk menyimpan output data
    cl_mem buffer = clCreateBuffer(context, CL_MEM_WRITE_ONLY, sizeof(char) * 100, NULL, NULL);

    // Langkah 8: Menentukan argumen kernel dan enqueue kernel untuk eksekusi
    clSetKernelArg(kernel, 0, sizeof(cl_mem), &buffer);
    size_t globalWorkSize = 1; // 1D work size
    clEnqueueNDRangeKernel(queue, kernel, 1, NULL, &globalWorkSize, NULL, 0, NULL, NULL);

    // Langkah 9: Baca hasil dari buffer
    char message[100];
    clEnqueueReadBuffer(queue, buffer, CL_TRUE, 0, sizeof(message), message, 0, NULL, NULL);

    // Langkah 10: Tampilkan hasil
    std::cout << message << std::endl;

    // Langkah 11: Cleanup
    clReleaseMemObject(buffer);
    clReleaseKernel(kernel);
    clReleaseProgram(program);
    clReleaseCommandQueue(queue);
    clReleaseContext(context);

    return 0;
}


//#include <stdio.h>
//#include <CL/cl.h>
//
//int main()
//{
//	cl_int CL_err = CL_SUCCESS;
//	cl_uint numPlatforms = 0;
//	CL_err = clGetPlatformIDs(0, NULL, &numPlatforms);
//
//	if (CL_err == CL_SUCCESS)
//		printf_s("%u platform(s) found\n", numPlatforms);
//	else
//		printf_s("clGetPlatformIDs(%i)\n", CL_err);
//	return 0;
//}