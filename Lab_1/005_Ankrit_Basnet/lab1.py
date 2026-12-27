{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "4ab9a230-9adb-4c26-aa67-50810fd8f72e",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "fa8264d4-bf03-4757-8fa3-a389edf6503b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter x1:  1\n",
      "Enter y1:  2\n",
      "Enter x2:  2\n",
      "Enter y2:  3\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "dx = 1.0\n",
      "dy = 1.0\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter age:  1\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Not eligible\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter x:  2\n",
      "Enter y:  2\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Quadrant I\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter a number:  3\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "3 x 1 = 3\n",
      "3 x 2 = 6\n",
      "3 x 3 = 9\n",
      "3 x 4 = 12\n",
      "3 x 5 = 15\n",
      "3 x 6 = 18\n",
      "3 x 7 = 21\n",
      "3 x 8 = 24\n",
      "3 x 9 = 27\n",
      "3 x 10 = 30\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter n:  33\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Sum: 561\n",
      "name : Aarav\n",
      "roll : 12\n",
      "marks : 89\n",
      "[3, 6, 9, 12, 15, 18, 21, 24, 27, 30]\n"
     ]
    }
   ],
   "source": [
    "x1 = float(input(\"Enter x1: \"))\n",
    "y1 = float(input(\"Enter y1: \"))\n",
    "x2 = float(input(\"Enter x2: \"))\n",
    "y2 = float(input(\"Enter y2: \"))\n",
    "dx = x2 - x1\n",
    "dy = y2 - y1\n",
    "print(\"dx =\", dx)\n",
    "print(\"dy =\", dy)\n",
    "\n",
    "\n",
    "age = int(input(\"Enter age: \"))\n",
    "if age >= 18:\n",
    "    print(\"Eligible\")\n",
    "else:\n",
    "    print(\"Not eligible\")\n",
    "\n",
    "\n",
    "x = float(input(\"Enter x: \"))\n",
    "y = float(input(\"Enter y: \"))\n",
    "if x == 0 and y == 0:\n",
    "    print(\"Origin\")\n",
    "elif x == 0:\n",
    "    print(\"Y-axis\")\n",
    "elif y == 0:\n",
    "    print(\"X-axis\")\n",
    "elif x > 0 and y > 0:\n",
    "    print(\"Quadrant I\")\n",
    "elif x < 0 and y > 0:\n",
    "    print(\"Quadrant II\")\n",
    "elif x < 0 and y < 0:\n",
    "    print(\"Quadrant III\")\n",
    "else:\n",
    "    print(\"Quadrant IV\")\n",
    "\n",
    "\n",
    "num = int(input(\"Enter a number: \"))\n",
    "for i in range(1, 11):\n",
    "    print(f\"{num} x {i} = {num * i}\")\n",
    "\n",
    "\n",
    "n = int(input(\"Enter n: \"))\n",
    "total = sum(range(1, n + 1))\n",
    "print(\"Sum:\", total)\n",
    "\n",
    "\n",
    "student = {\n",
    "    \"name\": \"Aarav\",\n",
    "    \"roll\": 12,\n",
    "    \"marks\": 89\n",
    "}\n",
    "for key, value in student.items():\n",
    "    print(key, \":\", value)\n",
    "\n",
    "\n",
    "multiples_of_3 = [3 * i for i in range(1, 11)]\n",
    "print(multiples_of_3)\n",
    "\n",
    "\n",
    "def is_even(n):\n",
    "    return n % 2 == 0\n",
    "\n",
    "\n",
    "def slope(p1, p2):\n",
    "    x1_p, y1_p = p1\n",
    "    x2_p, y2_p = p2\n",
    "    dx_p = x2_p - x1_p\n",
    "    if dx_p == 0:\n",
    "        return None\n",
    "    return (y2_p - y1_p) / dx_p"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.11"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
