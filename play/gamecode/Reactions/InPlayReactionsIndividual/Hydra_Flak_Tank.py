async def hydra_flak_tank(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction, og_num, og_pla, og_pos):
        if player_owning_card.get_card_given_pos(planet_pos, unit_pos).card_moved_recently:
            primary_player.set_once_per_phase_used_given_pos(og_pla, og_pos, True)
            damage = 1
            if player_owning_card.get_flying_given_pos(planet_pos, unit_pos):
                damage = 2
            elif player_owning_card.get_mobile_given_pos(planet_pos, unit_pos):
                damage = 2
            self.queue_special_damage_begins_sound()
            player_owning_card.assign_damage_to_pos(planet_pos, unit_pos, damage, rickety_warbuggy=True)
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target", "Not a valid target for Hydra Flak Tank.")
