import mpi.MPI;

public class ArraySumMPI {

    public static void main(String[] args) {

        MPI.Init(args);

        int rank = MPI.COMM_WORLD.Rank();
        int size = MPI.COMM_WORLD.Size();

        int[] array = {1,2,3,4,5,6,7,8,9,10}; // Sample array
        int n = array.length;

        int localSum = 0;
        int[] globalSum = new int[1]; // MPI needs array for reduce

        // Calculate start and end index
        int startIndex = rank * (n / size);
        int endIndex;

        if (rank == size - 1) {
            endIndex = n - 1; // last process handles remaining
        } else {
            endIndex = startIndex + (n / size) - 1;
        }

        // Calculate local sum
        for (int i = startIndex; i <= endIndex; i++) {
            localSum += array[i];
        }

        // Reduce to get global sum at root (rank 0)
        MPI.COMM_WORLD.Reduce(
                new int[]{localSum}, 0,
                globalSum, 0,
                1, MPI.INT, MPI.SUM, 0
        );

        // Print result at root process
        if (rank == 0) {
            System.out.println("Global sum: " + globalSum[0]);
        }

        MPI.Finalize();
    }
}