from record_adt import LabGearADT


def main():
    # Verified: Personalized setup for Student ID 20241000082 (N=7, Y=10, step=10)
    adt = LabGearADT(
        student_id="20241000082",
        full_name="Cruz, Johann Summer C.",
        capacity=7,
    )
    adt.initialize()

    readings = [10, 20, 30, 40, 50, 60, 70]
    for item in readings:
        adt.insert_record(item)

    # Attempt item N + 1 (8th item) to verify overflow finiteness
    adt.insert_record(80)

    adt.display_all()
    metrics = adt.compute_refined_metric()
    print("Refined Metrics:", metrics)


if __name__ == "__main__":
    main()