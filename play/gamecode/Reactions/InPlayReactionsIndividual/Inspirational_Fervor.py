async def inspirational_fervor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == primary_player.number:
            if reaction.misc_target_planet == planet_pos:
                if primary_player.get_card_type_given_pos(planet_pos, unit_pos) != "Warlord":
                    reaction.chosen_first_card = True
                    if reaction.misc_target_unit == (-1, -1):
                        reaction.misc_target_unit = (planet_pos, unit_pos)
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
                    elif reaction.misc_target_unit_2 == (-1, -1):
                        reaction.misc_target_unit_2 = (planet_pos, unit_pos)
                        primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos, "blue")
