import java.util.*;

 class age {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String input = sc.nextLine().trim();

        String[] parts = input.split(",");
        int n = parts.length;

        int teacherAge = Integer.parseInt(parts[n - 1].trim());
        int[] students = new int[n - 1];

        for (int i = 0; i < n - 1; i++) {
            students[i] = Integer.parseInt(parts[i].trim());
        }

        Arrays.sort(students);

        int left = 0, right = students.length - 1;
        int minDiff = Integer.MAX_VALUE;
        int bestSum = Integer.MAX_VALUE;
        int age1 = 0, age2 = 0;

        while (left < right) {
            int sum = students[left] + students[right];
            int diff = Math.abs(sum - teacherAge);

            if (diff < minDiff || (diff == minDiff && sum < bestSum)) {
                minDiff = diff;
                bestSum = sum;
                age1 = students[left];
                age2 = students[right];
            }

            if (sum < teacherAge) {
                left++;
            } else {
                right--;
            }
        }

        System.out.println(age1 + " and " + age2);
    }
}

