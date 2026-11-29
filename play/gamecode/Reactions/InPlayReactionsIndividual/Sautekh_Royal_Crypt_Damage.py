async def sautekh_royal_crypt_damage(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if game_update_string[1] == secondary_player.number:
            if reaction.misc_misc[planet_pos]:
                self.queue_special_damage_begins_sound()
                reaction.misc_misc_2.append((planet_pos, unit_pos))
                reaction.misc_misc[planet_pos] = False
                secondary_player.set_aiming_reticle_in_play(planet_pos, unit_pos)
