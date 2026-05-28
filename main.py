from Bio import SeqIO
import matplotlib.pyplot as plt

#reading the DNA sequences
records = list(SeqIO.parse("dna_sequence.fasta", "fasta"))

healthy = str(records[0].seq)
mutated = str(records[1].seq)

print("Healthy DNA:", healthy )
print("Mutated DNA:", mutated)

mutation_position = []

#Comparing the DNA sequences 
for i in range(len(healthy)):
    if healthy[i] != mutated[i]:
        mutation_position.append(i)

        print(f"\nMutation found at position {i + 1}")
        print(f"{healthy[i]} -> {mutated[i]}")

#Visualizing mutuation positions 
plt.figure(figsize=(10,5))
plt.hist(mutation_position, bins=len(mutation_position))
plt.bar(range(len(mutation_position)), mutation_position)
plt.title("Mutation Positions")
plt.xlabel("DNA Position")
plt.ylabel("Mutation Count")

plt.show()

#Adding mutation percentage
total_bases = len(healthy)
total_mutations = len(mutation_position)
mutation_percentage = (total_mutations / total_bases) * 100 
print(f"\nMutation Percentage: {mutation_percentage:.2f}%")
