async def castellan_crowe_bloodied(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.spend_faith_given_pos(planet_pos, unit_pos, 1):
            og_pla, og_pos = self.action_object.position_of_actioned_card
            primary_player.increase_attack_of_unit_at_pos(og_pla, og_pos, 3, expiration="NEXT")
            self.mask_jain_zar_check_actions(primary_player, secondary_player)
            primary_player.reset_aiming_reticle_in_play(og_pla, og_pos)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "No faith on that unit to spend.")
