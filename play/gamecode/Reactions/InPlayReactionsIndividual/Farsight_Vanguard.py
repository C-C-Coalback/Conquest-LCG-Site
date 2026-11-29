async def farsight_vanguard(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if not reaction.chosen_first_card:
            if primary_player.get_number() == game_update_string[1]:
                if og_pla != planet_pos or og_pos != unit_pos:
                    reaction.chosen_first_card = True
                    reaction.misc_target_unit = (planet_pos, unit_pos)
                    primary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
