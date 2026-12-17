async def khymera_den(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                self.action_object.position_of_actioned_card[1])
    i = 0
    while i < len(primary_player.headquarters):
        if primary_player.get_name_given_pos(-2, i) == "Khymera":
            if primary_player.get_aiming_reticle_in_play(-2, i) == "blue":
                if primary_player.move_unit_to_planet(-2, i, chosen_planet):
                    i = i - 1
        i = i + 1
    for i in range(7):
        if i != chosen_planet:
            j = 0
            while j < primary_player.count_units_at_planet(i):
                if primary_player.get_aiming_reticle_in_play(i, j) == "blue":
                    if primary_player.get_name_given_pos(i, j) == "Khymera":
                        if primary_player.move_unit_to_planet(i, j, chosen_planet):
                            j = j - 1
                j = j + 1
    primary_player.reset_all_aiming_reticles_play_hq()
    self.action_cleanup()
