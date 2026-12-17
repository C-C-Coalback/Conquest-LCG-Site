from ... import CardClasses

async def improbable_runt_machine(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        if primary_player.check_for_trait_given_pos(planet_pos, unit_pos, "Runt"):
            name_card = primary_player.get_name_given_pos(planet_pos, unit_pos)
            card_to_add = CardClasses.AttachmentCard(name_card, "", "Copilot.", 0, "Orks", "Common",
                                                     0, False)
            primary_player.attach_card(card_to_add, self.action_object.position_of_actioned_card[0],
                                       self.action_object.position_of_actioned_card[1])
            primary_player.reset_aiming_reticle_in_play(self.action_object.position_of_actioned_card[0],
                                                        self.action_object.position_of_actioned_card[1])
            self.mask_jain_zar_check_actions(primary_player, secondary_player)
            primary_player.remove_card_from_play(planet_pos, unit_pos, proper_remove=False)
            self.action_cleanup()
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Unit is not a Runt unit.")
